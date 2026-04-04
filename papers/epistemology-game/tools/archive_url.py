#!/home/xertrov/src/bayesian-inconsistencies/.venv/bin/python
"""
Archive a single URL into the cf-sources research directory.

Integrates with the existing scrape_cf.py index and file structure.
Designed to be called ad-hoc by agents or humans when they encounter
an interesting link while reading through the corpus.

Usage:
    python tools/archive_url.py <url>                    # Download and convert
    python tools/archive_url.py <url> --note "why it matters"  # With a note
    python tools/archive_url.py --batch urls.txt         # Download a list of URLs

Examples:
    python tools/archive_url.py https://curi.us/1234-some-post
    python tools/archive_url.py https://example.com/paper.html --note "cited in organizing-rational-discussion"
"""

import urllib.request
import urllib.error
import html as html_mod
import re
import sys
import json
import hashlib
from pathlib import Path
from datetime import datetime

from bs4 import BeautifulSoup
from markdownify import markdownify as md_convert

# --- Config (same as scrape_cf.py) ---
SCRIPT_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPT_DIR.parent
OUTPUT_DIR = PROJECT_DIR / "docs" / "research" / "cf-sources"
RAW_DIR = OUTPUT_DIR / "raw-html"
MD_DIR = OUTPUT_DIR / "markdown"
INDEX_FILE = OUTPUT_DIR / "url-index.json"

HEADERS = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0'}


def url_to_slug(url: str) -> str:
    path = re.sub(r'https?://(www\.)?', '', url)
    slug = re.sub(r'[^a-z0-9-]', '-', path.lower().strip('/'))
    slug = re.sub(r'-+', '-', slug).strip('-')
    if len(slug) > 120:
        h = hashlib.md5(url.encode()).hexdigest()[:8]
        slug = slug[:110] + '-' + h
    return slug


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


def extract_title(soup: BeautifulSoup) -> str:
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
    content_el = None

    # Try site-specific selectors
    if 'criticalfallibilism.com' in url:
        content_el = soup.find(class_='gh-content') or soup.find(class_='post-content') or soup.find('article')
    elif 'curi.us' in url:
        content_el = soup.find(class_='body') or soup.find('article') or soup.find(class_='post')
    elif 'elliottemple.com' in url:
        content_el = soup.find(class_='essay-body') or soup.find('article') or soup.find(class_='content')
    elif 'discuss.criticalfallibilism.com' in url:
        posts = soup.find_all(class_='cooked')
        if posts:
            combined = '\n\n---\n\n'.join(str(p) for p in posts)
            content_el = BeautifulSoup(combined, 'html.parser')

    # Generic fallback
    if not content_el:
        content_el = soup.find('main') or soup.find('article') or soup.find(class_='content')
    if not content_el:
        content_el = soup.find('body')
        if content_el:
            for tag in content_el.find_all(['nav', 'header', 'footer', 'aside', 'script', 'style', 'noscript']):
                tag.decompose()

    if not content_el:
        return ""

    result = md_convert(str(content_el), heading_style="ATX", bullets="-", strip=['img', 'figure', 'figcaption'])
    result = re.sub(r'\n{3,}', '\n\n', result)
    result = re.sub(r'[ \t]+\n', '\n', result)
    return result.strip()


def archive_url(url: str, note: str = "") -> dict:
    """
    Download a URL, save raw HTML + markdown, update the index.
    Returns dict with status info.
    """
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    MD_DIR.mkdir(parents=True, exist_ok=True)

    index = load_index()
    slug = url_to_slug(url)
    raw_path = RAW_DIR / f"{slug}.html"
    md_path = MD_DIR / f"{slug}.md"

    # Check if already archived
    if raw_path.exists() and md_path.exists() and md_path.stat().st_size > 100:
        info = index.get("downloaded", {}).get(url, {})
        print(f"Already archived: {slug}")
        print(f"  Markdown: {md_path}")
        print(f"  Title: {info.get('title', '?')}")
        print(f"  Chars: {info.get('chars', '?')}")
        return {"status": "already_exists", "slug": slug, "md_path": str(md_path)}

    # Fetch
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode('utf-8', errors='replace')
    except Exception as e:
        print(f"FAIL: {url} — {e}")
        if url not in index.get("failed", []):
            index.setdefault("failed", []).append(url)
        save_index(index)
        return {"status": "failed", "error": str(e)}

    # Save raw HTML
    raw_path.write_text(raw)

    # Parse and extract
    soup = BeautifulSoup(raw, 'html.parser')
    title = extract_title(soup)
    content = extract_content(soup, url)

    # Determine domain
    domain = "unknown"
    if 'criticalfallibilism.com' in url:
        domain = "cf"
    elif 'curi.us' in url:
        domain = "curi"
    elif 'elliottemple.com' in url:
        domain = "et"
    elif 'discuss.criticalfallibilism.com' in url:
        domain = "cf-forum"

    # Build markdown with frontmatter
    note_line = f"note: \"{note}\"\n" if note else ""
    md_text = (
        f"---\n"
        f"url: {url}\n"
        f"title: \"{title}\"\n"
        f"slug: {slug}\n"
        f"domain: {domain}\n"
        f"{note_line}"
        f"archived: {datetime.now().isoformat()}\n"
        f"---\n\n"
        f"# {title}\n\n"
        f"{content}"
    )
    md_path.write_text(md_text)

    # Update index
    if url not in index.get("discovered", {}):
        index.setdefault("discovered", {})[url] = {
            "domain": domain,
            "found": datetime.now().isoformat(),
            "via": "adhoc-archive"
        }
    index.setdefault("downloaded", {})[url] = {
        "slug": slug,
        "title": title,
        "chars": len(content),
        "downloaded": datetime.now().isoformat(),
    }
    if note:
        index["downloaded"][url]["note"] = note
    save_index(index)

    print(f"OK: {title} ({len(content)} chars)")
    print(f"  Markdown: {md_path}")
    return {"status": "ok", "slug": slug, "title": title, "chars": len(content), "md_path": str(md_path)}


def main():
    args = sys.argv[1:]

    if not args or args[0] in ('-h', '--help'):
        print(__doc__)
        return

    # Batch mode
    if args[0] == '--batch':
        if len(args) < 2:
            print("Usage: archive_url.py --batch <file-with-urls>")
            return
        urls_file = Path(args[1])
        note = ""
        if '--note' in args:
            note_idx = args.index('--note')
            note = args[note_idx + 1] if note_idx + 1 < len(args) else ""
        urls = [line.strip() for line in urls_file.read_text().splitlines() if line.strip() and not line.startswith('#')]
        print(f"Archiving {len(urls)} URLs...")
        for url in urls:
            archive_url(url, note=note)
        return

    # Single URL mode
    url = args[0]
    note = ""
    if '--note' in args:
        note_idx = args.index('--note')
        note = args[note_idx + 1] if note_idx + 1 < len(args) else ""

    archive_url(url, note=note)


if __name__ == '__main__':
    main()
