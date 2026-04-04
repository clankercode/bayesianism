#!/home/xertrov/src/bayesian-inconsistencies/.venv/bin/python
"""
Scrape criticalfallibilism.com, curi.us, and elliottemple.com for CF content.

Saves raw HTML and converted markdown to docs/research/cf-sources/.
Discovers new links by crawling pages on the same domain.
Maintains a persistent index of all discovered and downloaded URLs.
Idempotent: re-running skips already-downloaded pages.

Usage:
    python3 tools/scrape_cf.py                  # Full run: discover + download
    python3 tools/scrape_cf.py --discover-only   # Just discover URLs, don't download
    python3 tools/scrape_cf.py --download-only   # Download from existing URL list
    python3 tools/scrape_cf.py --re-extract      # Re-convert cached HTML to markdown (no network)
    python3 tools/scrape_cf.py --status           # Show download status

Requires: pip install beautifulsoup4 markdownify
  (or: uv pip install beautifulsoup4 markdownify)
"""

import urllib.request
import urllib.error
import html as html_mod
import re
import sys
import json
import time
import hashlib
from pathlib import Path
from datetime import datetime

from bs4 import BeautifulSoup
from markdownify import markdownify as md

# --- Config ---
SCRIPT_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPT_DIR.parent
OUTPUT_DIR = PROJECT_DIR / "docs" / "research" / "cf-sources"
RAW_DIR = OUTPUT_DIR / "raw-html"
MD_DIR = OUTPUT_DIR / "markdown"
INDEX_FILE = OUTPUT_DIR / "url-index.json"

HEADERS = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0'}
DELAY = 0.4  # seconds between requests — be polite

# --- Seed URLs ---

CF_SEEDS = [
    "https://criticalfallibilism.com/posts/",
    "https://criticalfallibilism.com/",
]

KNOWN_CF_POSTS = [
    "https://criticalfallibilism.com/organizing-rational-discussion/",
    "https://criticalfallibilism.com/debate-policies-introduction/",
    "https://criticalfallibilism.com/what-nodes-go-in-debate-trees-and-other-debate-tree-questions/",
    "https://criticalfallibilism.com/weighty-arguments-or-decisive-arguments/",
    "https://criticalfallibilism.com/ideas-should-be-judged-as-refuted-or-non-refuted/",
    "https://criticalfallibilism.com/regular-arguments/",
    "https://criticalfallibilism.com/debate-criticism-argument-strengths-and-intuitions/",
    "https://criticalfallibilism.com/paths-forward-summary/",
    "https://criticalfallibilism.com/organized-writing-based-on-a-tree/",
]

CURI_SEEDS = [
    "https://curi.us/",
    "https://curi.us/2387-igcs",
    "https://curi.us/2230-tracking-discussions",
    "https://curi.us/2229-discussion-trees-with-example",
    "https://curi.us/2601-a-plan-for-making-progress-debate-policies",
    "https://curi.us/2441-tree-state-of-the-critical-rationalism-debate",
    "https://curi.us/1631-paths-forward",
    "https://curi.us/2100-sample-paths-forward-dialog",
    "https://curi.us/2173-judging-experts-by-the-objective-state-of-the-debate",
]

ET_SEEDS = [
    "https://www.elliottemple.com/essays/discussion-trees",
    "https://www.elliottemple.com/essays/fallible-ideas",
    "https://www.elliottemple.com/essays",
]

CF_FORUM_SEEDS = [
    "https://discuss.criticalfallibilism.com/t/debate-trees-website/2159",
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def fetch(url: str, timeout: int = 20) -> str:
    """Fetch a URL and return raw HTML."""
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode('utf-8', errors='replace')


def url_to_slug(url: str) -> str:
    """Convert URL to a filesystem-safe slug."""
    path = re.sub(r'https?://(www\.)?', '', url)
    slug = re.sub(r'[^a-z0-9-]', '-', path.lower().strip('/'))
    slug = re.sub(r'-+', '-', slug).strip('-')
    if len(slug) > 120:
        h = hashlib.md5(url.encode()).hexdigest()[:8]
        slug = slug[:110] + '-' + h
    return slug


def extract_title(soup: BeautifulSoup) -> str:
    """Extract the best title from a page."""
    # Try og:title first, then <title>, then first h1
    og = soup.find('meta', property='og:title')
    if og and og.get('content'):
        return og['content'].strip()
    if soup.title and soup.title.string:
        return soup.title.string.strip()
    h1 = soup.find('h1')
    if h1:
        return h1.get_text(strip=True)
    return ""


def extract_content(soup: BeautifulSoup, url: str) -> str:
    """Extract main article content as markdown using BeautifulSoup + markdownify."""

    content_el = None

    # Ghost CMS (criticalfallibilism.com)
    if 'criticalfallibilism.com' in url:
        # Ghost uses gh-content class
        content_el = soup.find(class_='gh-content')
        if not content_el:
            content_el = soup.find(class_='post-content')
        if not content_el:
            content_el = soup.find('article')

    # curi.us
    elif 'curi.us' in url:
        # curi.us has the post body in a specific div
        content_el = soup.find(class_='body')
        if not content_el:
            content_el = soup.find('article')
        if not content_el:
            content_el = soup.find(class_='post')

    # elliottemple.com
    elif 'elliottemple.com' in url:
        content_el = soup.find(class_='essay-body')
        if not content_el:
            content_el = soup.find('article')
        if not content_el:
            content_el = soup.find(class_='content')

    # discuss.criticalfallibilism.com (Discourse)
    elif 'discuss.criticalfallibilism.com' in url:
        # Discourse puts posts in .cooked class
        posts = soup.find_all(class_='cooked')
        if posts:
            combined = '\n\n---\n\n'.join(str(p) for p in posts)
            content_el = BeautifulSoup(combined, 'html.parser')

    # Generic fallback
    if not content_el:
        content_el = soup.find('main') or soup.find('article') or soup.find(class_='content')

    if not content_el:
        # Last resort: use body but strip nav/header/footer/sidebar
        content_el = soup.find('body')
        if content_el:
            for tag in content_el.find_all(['nav', 'header', 'footer', 'aside', 'script', 'style', 'noscript']):
                tag.decompose()

    if not content_el:
        return ""

    # Convert to markdown
    result = md(str(content_el), heading_style="ATX", bullets="-", strip=['img', 'figure', 'figcaption'])

    # Clean up excessive whitespace
    result = re.sub(r'\n{3,}', '\n\n', result)
    result = re.sub(r'[ \t]+\n', '\n', result)

    return result.strip()


def extract_links(soup: BeautifulSoup, base_url: str) -> set:
    """Extract all same-domain and cross-domain CF/curi links from a page."""
    links = set()

    for a in soup.find_all('a', href=True):
        href = a['href']

        # Normalize
        if href.startswith('//'):
            href = 'https:' + href
        elif href.startswith('/'):
            # Relative URL — need base domain
            from urllib.parse import urlparse
            parsed = urlparse(base_url)
            href = f"{parsed.scheme}://{parsed.netloc}{href}"

        # Only keep URLs we care about
        dominated = False
        for domain in ['criticalfallibilism.com', 'curi.us', 'elliottemple.com']:
            if domain in href:
                dominated = True
                break
        if not dominated:
            continue

        # Filter out non-content URLs
        skip_patterns = [
            r'/page/\d+', r'/tag/', r'/author/', r'/category/',
            r'/wp-', r'/feed/', r'/rss/', r'/ghost/', r'/portal/',
            r'/webmentions/', r'/comments/', r'#', r'/p/',
            r'\.(jpg|png|gif|svg|css|js|xml|pdf|zip|mp3|mp4)',
            r'/cdn-cgi/', r'/content/images/',
        ]
        if any(re.search(p, href, re.IGNORECASE) for p in skip_patterns):
            continue

        # Normalize trailing slash
        if not href.endswith('/') and '.' not in href.split('/')[-1] and '?' not in href:
            href = href + '/'

        links.add(href)

    return links


# ---------------------------------------------------------------------------
# Index management
# ---------------------------------------------------------------------------

def load_index() -> dict:
    if INDEX_FILE.exists():
        with open(INDEX_FILE) as f:
            return json.load(f)
    return {"discovered": {}, "downloaded": {}, "failed": [], "last_run": None}


def save_index(index: dict):
    index["last_run"] = datetime.now().isoformat()
    INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(INDEX_FILE, 'w') as f:
        json.dump(index, f, indent=2)


# ---------------------------------------------------------------------------
# Discovery
# ---------------------------------------------------------------------------

def discover_urls(index: dict) -> dict:
    """Discover post URLs by crawling archive pages and seeds."""
    print("=== Discovering URLs ===\n")

    all_new = {}  # url -> domain

    # --- criticalfallibilism.com ---
    print("Crawling criticalfallibilism.com...")
    cf_posts = set(KNOWN_CF_POSTS)

    # Paginated /posts/ archive
    page = 1
    while page <= 30:
        url = f"https://criticalfallibilism.com/posts/" if page == 1 else f"https://criticalfallibilism.com/posts/page/{page}/"
        try:
            raw = fetch(url)
            soup = BeautifulSoup(raw, 'html.parser')
            new_links = extract_links(soup, url)
            cf_only = {l for l in new_links if 'criticalfallibilism.com' in l}
            before = len(cf_posts)
            cf_posts.update(cf_only)
            added = len(cf_posts) - before
            print(f"  page {page}: {len(cf_only)} links, {added} new (total: {len(cf_posts)})")

            # Check for next page link
            has_next = soup.find('a', href=re.compile(f'/posts/page/{page+1}/'))
            if not has_next and f'page/{page+1}' not in raw:
                break
            page += 1
            time.sleep(DELAY)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"  page {page}: 404, stopping pagination")
                break
            print(f"  page {page}: HTTP {e.code}")
            break
        except Exception as e:
            print(f"  page {page}: {e}")
            break

    # Cross-links from cached HTML
    cross = 0
    for html_file in sorted(RAW_DIR.glob("criticalfallibilism-com-*.html")):
        try:
            soup = BeautifulSoup(html_file.read_text(), 'html.parser')
            for link in extract_links(soup, f"https://criticalfallibilism.com/"):
                if 'criticalfallibilism.com' in link and link not in cf_posts:
                    cf_posts.add(link)
                    cross += 1
        except:
            pass
    if cross:
        print(f"  +{cross} from cached cross-links")

    print(f"  Total CF: {len(cf_posts)}")
    for url in cf_posts:
        all_new[url] = "cf"

    # --- curi.us ---
    print("\nCrawling curi.us...")
    curi_posts = set(CURI_SEEDS)

    for page_url in ["https://curi.us/"] + [f"https://curi.us/page/{i}" for i in range(1, 15)]:
        try:
            raw = fetch(page_url)
            soup = BeautifulSoup(raw, 'html.parser')
            before = len(curi_posts)
            for link in extract_links(soup, page_url):
                if 'curi.us' in link:
                    curi_posts.add(link)
            added = len(curi_posts) - before
            if added > 0:
                print(f"  {page_url}: +{added} (total: {len(curi_posts)})")
            time.sleep(DELAY)
        except urllib.error.HTTPError:
            continue
        except Exception as e:
            print(f"  {page_url}: {e}")

    # Cross-links from cached HTML
    cross = 0
    for html_file in sorted(RAW_DIR.glob("curi-us-*.html")):
        try:
            soup = BeautifulSoup(html_file.read_text(), 'html.parser')
            for link in extract_links(soup, "https://curi.us/"):
                if 'curi.us' in link and link not in curi_posts:
                    curi_posts.add(link)
                    cross += 1
        except:
            pass
    if cross:
        print(f"  +{cross} from cached cross-links")

    print(f"  Total curi.us: {len(curi_posts)}")
    for url in curi_posts:
        all_new[url] = "curi"

    # --- elliottemple.com ---
    print("\nCrawling elliottemple.com...")
    et_posts = set(ET_SEEDS)
    try:
        raw = fetch("https://www.elliottemple.com/essays")
        soup = BeautifulSoup(raw, 'html.parser')
        for link in extract_links(soup, "https://www.elliottemple.com/essays"):
            if 'elliottemple.com' in link:
                et_posts.add(link)
        print(f"  Essays index: {len(et_posts)} total")
    except Exception as e:
        print(f"  Essays: {e}")
    for url in et_posts:
        all_new[url] = "et"

    # --- CF forum ---
    for url in CF_FORUM_SEEDS:
        all_new[url] = "cf-forum"

    # Update index
    added = 0
    for url, domain in all_new.items():
        if url not in index["discovered"]:
            index["discovered"][url] = {"domain": domain, "found": datetime.now().isoformat()}
            added += 1

    print(f"\nDiscovery complete: {len(index['discovered'])} total ({added} new)")
    print(f"  Index saved to: {INDEX_FILE}")
    return index


# ---------------------------------------------------------------------------
# Download
# ---------------------------------------------------------------------------

def download_all(index: dict) -> dict:
    """Download all discovered URLs, saving raw HTML and markdown."""
    print("\n=== Downloading ===\n")

    urls = sorted(index["discovered"].keys())
    total = len(urls)
    ok = skip = fail = 0
    new_cross = set()

    for i, url in enumerate(urls):
        slug = url_to_slug(url)
        raw_path = RAW_DIR / f"{slug}.html"
        md_path = MD_DIR / f"{slug}.md"

        # Skip if already done
        if raw_path.exists() and md_path.exists() and md_path.stat().st_size > 100:
            skip += 1
            continue

        # Skip previously failed URLs (404s etc)
        if url in index.get("failed", []):
            fail += 1
            continue

        try:
            raw = fetch(url)

            # Save raw HTML
            raw_path.write_text(raw)

            # Parse and extract
            soup = BeautifulSoup(raw, 'html.parser')
            title = extract_title(soup)
            content = extract_content(soup, url)

            # Frontmatter + content
            md_text = (
                f"---\n"
                f"url: {url}\n"
                f"title: \"{title}\"\n"
                f"slug: {slug}\n"
                f"downloaded: {datetime.now().isoformat()}\n"
                f"---\n\n"
                f"# {title}\n\n"
                f"{content}"
            )
            md_path.write_text(md_text)

            index["downloaded"][url] = {
                "slug": slug,
                "title": title,
                "chars": len(content),
                "downloaded": datetime.now().isoformat(),
            }

            # Discover cross-links
            for link in extract_links(soup, url):
                if link not in index["discovered"]:
                    new_cross.add(link)

            ok += 1
            chars = len(content)
            print(f"  [{ok+skip+fail}/{total}] {title[:55]} ({chars} chars)")

            # Save index every 10 downloads so progress isn't lost on interrupt
            if ok % 10 == 0:
                save_index(index)

            time.sleep(DELAY)

        except Exception as e:
            fail += 1
            if url not in index.get("failed", []):
                index.setdefault("failed", []).append(url)
            print(f"  [{ok+skip+fail}/{total}] FAIL: {url_to_slug(url)[:55]} — {e}")
            # Save index on failure too so failed URLs are persisted
            save_index(index)

    if new_cross:
        for link in new_cross:
            domain = "cf" if "criticalfallibilism" in link else "curi" if "curi.us" in link else "et"
            index["discovered"][link] = {"domain": domain, "found": datetime.now().isoformat(), "via": "cross-link"}
        print(f"\n  Found {len(new_cross)} new cross-links. Run again to download them.")

    print(f"\nResults: {ok} new, {skip} skipped, {fail} failed")
    return index


def re_extract_all():
    """Re-convert all cached HTML to markdown (no network)."""
    print("=== Re-extracting markdown from cached HTML ===\n")
    ok = 0
    files = sorted(RAW_DIR.glob("*.html"))
    for html_file in files:
        slug = html_file.stem
        md_path = MD_DIR / f"{slug}.md"
        try:
            raw = html_file.read_text()
            soup = BeautifulSoup(raw, 'html.parser')

            # Recover URL from existing markdown frontmatter
            url = ""
            if md_path.exists():
                for line in md_path.read_text().split('\n')[:5]:
                    if line.startswith('url:'):
                        url = line.split(':', 1)[1].strip()
                        break

            title = extract_title(soup)
            content = extract_content(soup, url)

            md_text = (
                f"---\n"
                f"url: {url}\n"
                f"title: \"{title}\"\n"
                f"slug: {slug}\n"
                f"extracted: {datetime.now().isoformat()}\n"
                f"---\n\n"
                f"# {title}\n\n"
                f"{content}"
            )
            md_path.write_text(md_text)
            ok += 1
            print(f"  {slug[:60]} ({len(content)} chars)")
        except Exception as e:
            print(f"  FAIL: {slug[:60]} — {e}")
    print(f"\nRe-extracted {ok}/{len(files)} files")


def show_status(index: dict):
    """Show current download status."""
    discovered = len(index.get("discovered", {}))
    downloaded = len(index.get("downloaded", {}))
    failed = len(index.get("failed", []))

    print(f"URLs discovered: {discovered}")
    print(f"URLs downloaded: {downloaded}")
    print(f"URLs failed:     {failed}")
    print(f"Remaining:       {discovered - downloaded - failed}")

    if index.get("last_run"):
        print(f"Last run:        {index['last_run']}")

    domains = {}
    for url, info in index.get("discovered", {}).items():
        d = info.get("domain", "?")
        domains[d] = domains.get(d, 0) + 1
    print(f"\nBy domain:")
    for d, c in sorted(domains.items()):
        dl = sum(1 for u, i in index.get("downloaded", {}).items() if index["discovered"].get(u, {}).get("domain") == d)
        print(f"  {d}: {c} discovered, {dl} downloaded")

    if MD_DIR.exists():
        md_files = list(MD_DIR.glob("*.md"))
        total_kb = sum(f.stat().st_size for f in md_files) / 1024
        print(f"\nMarkdown files: {len(md_files)} ({total_kb:.0f} KB)")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    MD_DIR.mkdir(parents=True, exist_ok=True)

    args = set(sys.argv[1:])

    if '--status' in args:
        show_status(load_index())
        return

    if '--re-extract' in args:
        re_extract_all()
        return

    index = load_index()

    if '--download-only' not in args:
        index = discover_urls(index)
        save_index(index)

    if '--discover-only' not in args:
        index = download_all(index)
        save_index(index)

    print("\n=== Summary ===")
    show_status(index)


if __name__ == '__main__':
    main()
