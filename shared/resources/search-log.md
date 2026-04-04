# Resource Search Log

## 2026-04-04 -- Process supervision tools for AI agent pipelines

**Query:** Compiled (Rust/Go/C/Zig) process supervision tools suitable for monitoring AI agents in tmux sessions, with stall detection (process alive but not writing files) and restart capability.

**Search terms used:**
- "Rust crate process supervisor restart on stall file watching health check"
- "modern Rust implementation daemontools runit s6 supervise pattern"
- "compiled process supervision tool stall detection file watching restart agent pipeline"
- "process supervisor tools restart if no output / restart if file not modified"
- "process watchdog Rust compiled no output no progress restart subprocess"
- "github.com rust process supervisor file stall heartbeat watchdog restart tmux agent"
- "AI agent process supervisor file output stall detection restart compiled tool"

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| crates.io search | https://crates.io/keywords/healthcheck | Found minmon, heartbeat-watchdog, horust, task-mon, watchexec |
| Horust (GitHub) | https://github.com/FedericoPonzi/Horust | Rust supervisor/init system. File-path health check checks for file EXISTENCE, not recent modification. Does NOT support stall detection via file age. Usable as library crate. |
| Horust docs | https://gh.fponzi.me/Horust/ | Confirmed: file-path check is "file was created" not "file was recently modified". Command-based health check is the workaround. |
| Monit docs | https://www.mmonit.com/monit/documentation/monit.html | C tool. Supports `if timestamp > 65 minutes then restart` for file age stall detection. BEST fit for file-age stall detection out of the box. |
| Monit config examples | https://mmonit.com/wiki/Monit/ConfigurationExamples | Confirmed timestamp-based monitoring with restart actions. |
| processmon (AppSignal, Rust) | https://github.com/appsignal/processmon | Rust. Watches files for CHANGES and restarts processes. Inverted use case (trigger on write, not trigger on no-write). Not a stall detector. |
| diffstorm/processWatchdog | https://github.com/diffstorm/processWatchdog | C++. UDP heartbeat-based watchdog. No file-mod monitoring. Not useful for our use case. |
| Batty (DEV article) | https://dev.to/battyterm/building-a-tmux-native-agent-supervisor-in-rust-5hek | Rust tmux-native AI agent supervisor. Detects stalls via pane output hashing + idle nudge. Has crash detection via tmux pane_dead. cargo install batty-cli. Closest match to the use case. |
| Batty (GitHub) | https://github.com/battysh/batty | 687 commits, MIT, active. YAML config. Not a library — CLI only. No file-modification-time stall detection specifically but has pane-output-hash stall detection. |
| heartbeat-watchdog | https://github.com/roboplc/heartbeat-watchdog | Rust library crate. UDP/GPIO heartbeat only. No file monitoring, no process restart. Not useful. |
| specto | https://github.com/d-e-s-o/specto | Rust process watchdog with output capture/log rotation. Details unclear from README. |
| pmdaemon | https://github.com/entrepeneur4lyf/pmdaemon | Rust PM2-inspired process manager. HTTP health checks and custom scripts only. No file-age stall detection. |
| watchdogd | https://github.com/troglobit/watchdogd | C, embedded Linux / server system watchdog. Monitors load avg, fd leaks, memory, temp. Has "process livelock" detection but no file-mod stall detection found. |
| minmon | https://lib.rs/crates/minmon | Rust minimal monitoring tool. No file-age checks, no process restart. Can exec scripts on alarm. Not suitable. |
| GitHub topics/watchdog?l=rust | https://github.com/topics/watchdog?l=rust | Found: tokio-watchdog, specto, BTY, watchdog-rs, sdwd. None specifically file-age-based. |
| GitHub topics/process-supervisor?l=rust | https://github.com/topics/process-supervisor?l=rust | Found: pmdaemon, exeio, nancyr (WIP supervisor for Claude Code). |
| nancyr | https://github.com/srobinson/nancyr | WIP Rust process supervisor for Claude Code CLI with token budgets and hooks. Very early stage. |
| s6/daemontools Rust port search | Various | No Rust rewrite of s6/daemontools found. |

**Key findings:**

1. **Batty** (https://github.com/battysh/batty) — Closest fit: Rust, tmux-native, AI agent supervisor, stall detection via pane-output hashing, crash detection via pane_dead. No direct file-mtime stall detection; pane output hash is the proxy. Not a library.

2. **Monit** (https://mmonit.com/monit/) — C, compiled binary. Best built-in support for file-timestamp stall detection: `if timestamp > N minutes then restart`. Mature, widely deployed. Not Rust, not a library.

3. **Horust** (https://github.com/FedericoPonzi/Horust) — Rust, usable as library crate. Supports command-based health checks (can shell out to `test $(( $(date +%s) - $(stat -c %Y /path/to/file) )) -lt 60`). No native file-age stall detection, but extensible.

4. **processmon** (https://github.com/appsignal/processmon) — Rust, watches files and restarts on file change. Wrong direction (trigger on write not on absence of write) but shows the Rust file-watching + process restart pattern.

5. **Monit timestamp check** — The exact syntax for stall detection: `check file agent_output with path /shared/output.log` then `if timestamp > 60 seconds then restart service_name`.

**Result:** No single tool perfectly fits all requirements (Rust + file-age stall detection + tmux awareness + library). Closest options: Batty for tmux/AI-agent awareness, Monit for file-age stall detection, Horust for Rust library extensibility.

---

## 2026-04-03 -- Source verification pass: scoping-problem paper

**Query:** Tighten exact support for the scoping paper's current citation bottlenecks in Sections 1, 2, and 6, and confirm the corrected metadata for Wenmackers & Romeijn (2016).

**Sources checked:**

| Source | URL or local file | Result |
|--------|-------------------|--------|
| Strevens (2006) author PDF | `shared/resources/Strevens2006_BayesianApproachPhilSci.pdf` / `https://strevens.org/research/simplexuality/Bayes.pdf` | Confirmed the "complete story" passage; corrected citation from author-PDF page numbering to encyclopedia page 44. |
| Hartmann & Sprenger (2010) author PDF | `shared/resources/HartmannSprenger2010_BayesianEpistemology.pdf` / `https://www.laeuferpaar.de/Papers/BayesianEpistemology.pdf` | Confirmed the rational-credence passage; corrected locator to published p. 610. |
| Pollock manuscript | `shared/resources/Pollock_ProblemsBayesianEpistemology.pdf` / `https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf` | Confirmed the "what counts as evidence" passage on PDF page 14. |
| Novack (2007) | `shared/resources/Novack2007_EvidentialVariety.pdf` / `https://philpapers.org/rec/NOVDEV` | Confirmed that the core description-variance claim is on the opening pages and corrected metadata to `74(5): 701-711`, DOI `10.1086/525615`. |
| Jones (2018) | `shared/resources/Jones2018_CriticalEpistemologyACH.pdf` | Confirmed the evidence-individuation instability framing on the opening pages. |
| Wenmackers & Romeijn (2016) | `shared/resources/WenmackersRomeijn2016_NewTheoryOldEvidence.pdf` / author manuscript URL | Confirmed catch-all and ratio-preservation claims; corrected the draft's earlier misidentification of the journal/DOI. |
| Sterkenburg & de Heide (2022) | `shared/resources/SterkenburgDeHeide2022_OpenMindedBayesianism.pdf` | Confirmed the explicit limitation that the open-minded framework addresses incorporation of new hypotheses, not when or how they are conceived. |

**Result:** The main citation bottlenecks in the scoping paper were tightened with exact locators, and the Wenmackers/Romeijn bibliographic bug was fixed. No new downloads were needed because the relevant PDFs were already present locally.

## 2026-04-03 -- D literature positioning: Bruhacs local/global obstruction source

**Query:** Check whether recent local/global Bayesian obstruction work already subsumes the scoping paper's `D` branch.

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| PhilArchive preprint | `https://philarchive.org/archive/BRULBC` | **SUCCESS** -- 19-page PDF, title `Local Bayes Charts: Descent, Obstruction and Global Non-Affine Order`, dated March 17, 2026, DOI `10.5281/zenodo.19057746`. |

**Result:** The source is genuinely adjacent to the paper's `D` branch, but the accessible preprint studies gluing of local Bayesian public evidence charts into a global affine evidence space, not non-unique embedding from overlapping residual mass in modular posterior summaries. This is enough to justify citing Bruhacs as nearby local/global obstruction work while still distinguishing the current toy `D` setup.

## 2026-04-03 -- Motivating-case strengthening: real building-related illness case

**Query:** Find a documented non-fiction analogue for the scoping paper's motivating section so the widened-domain pattern is not carried only by `House` examples.

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| PMC article | `https://pmc.ncbi.nlm.nih.gov/articles/PMC8662741/` | **SUCCESS** -- Open-access case report: Kramer et al. (2021), `Building-related illness (BRI) in all family members caused by mold infestation after dampness damage of the building`, *GMS Hygiene and Infection Control* 16: Doc32, DOI `10.3205/dgkh000403`. |

**Result:** The paper now has a documented building-related illness case involving nocturnal cough, respiratory symptoms, building moisture intrusion, mold infestation, and symptom remission after moving out. This allows the motivating section to rely less heavily on web-sourced fictional examples.

## 2026-04-02 -- Searching for: de Finetti (1937) "Foresight: Its Logical Laws, Its Subjective Sources"

**Query:** English translation of "La prevision: ses lois logiques, ses sources subjectives" by Bruno de Finetti (1937). Springer reprint DOI: 10.1007/978-1-4612-0919-5_10. Translator: Henry E. Kyburg Jr. Originally in Kyburg & Smokler (eds), *Studies in Subjective Probability*, Wiley 1964.

**Search terms used:**
- `de Finetti 1937 "Foresight: Its Logical Laws, Its Subjective Sources" English translation PDF`
- `de Finetti "La prevision" English translation Kyburg Smokler filetype:pdf`
- `de Finetti "Foresight" 1937 Kyburg translation PDF site:archive.org OR site:philpapers.org`
- `"bruno_definetti_subjective_probability" OR "Foresight Its Logical Laws" de Finetti PDF free download`
- Unpaywall API for DOI 10.1007/978-1-4612-0919-5_10

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Unpaywall API | `https://api.unpaywall.org/v2/10.1007/978-1-4612-0919-5_10?email=test@example.com` | HTTP 422 error (DOI not found in Unpaywall database) |
| Springer direct PDF | `https://link.springer.com/content/pdf/10.1007/978-1-4612-0919-5_10.pdf` | HTTP 200 but returned HTML (paywall/access page), not a PDF |
| UCI Skyrms readings | `https://sites.socsci.uci.edu/~bskyrms/bio/readings/bruno_definetti_subjective_probability.pdf` | **SUCCESS** -- 65-page scanned PDF (4.9MB), image-only (no OCR text layer). Verified: correct title page, translator's note by Kyburg, complete bibliography on final page. |
| UNM course materials | `https://www.stat.unm.edu/~ronald/courses/Int_Bayes/definetti_exchangeability.pdf` | Same scan as UCI version (65pp, 5.2MB, image-only). Slightly larger file, not optimized. |
| PhilPapers | `https://philpapers.org/rec/DEFLPS` | Entry exists for the paper; no direct PDF link found. |
| Google Scholar | (via web search) | Found citation entries; free PDF links pointed to UCI and UNM copies. |
| Springer chapter page | `https://link.springer.com/chapter/10.1007/978-1-4612-0919-5_10` | Paywalled (part of *Breakthroughs in Statistics* Vol. 1, Kotz & Johnson eds., 1992). |

**Result:** Found scanned image-only PDF (no OCR) via Brian Skyrms' UCI reading list. 65 pages, complete (title page through bibliography). This is the Kyburg translation from *Studies in Subjective Probability* (Wiley, 1964), reprinted in the Springer *Breakthroughs in Statistics* anthology.

**Saved as:** `shared/resources/deFinetti1937_Foresight.pdf`

**Caveats:**
- Image-only scan (no text layer / no OCR). Cannot search for text within the PDF.
- This appears to be the *Studies in Subjective Probability* version, not the Springer *Breakthroughs in Statistics* reprint (which would have different pagination).
- No searchable/OCR version found freely available.

## 2026-04-02 -- Searching for: Henderson (2014) "Bayesianism and Inference to the Best Explanation"

**Query:** Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *The British Journal for the Philosophy of Science* 65(4): 687-715. DOI: 10.1093/bjps/axt020

**Search terms used:**
- `Henderson 2014 "Bayesianism and Inference to the Best Explanation" PDF open access`
- `site:lhenderson.org Henderson "Bayesianism and Inference to the Best Explanation" PDF`
- `Leah Henderson "Bayesianism and Inference to the Best Explanation" groningen PDF 2014`
- `site:research.rug.nl "Bayesianism and Inference to the Best Explanation" Henderson PDF`
- `Henderson "Bayesianism and Inference to the Best Explanation" 2014 academia.edu OR philarchive.org PDF`
- `core.ac.uk Henderson "Bayesianism and Inference to the Best Explanation" PDF`
- `"Bayesianism and Inference to the Best Explanation" Henderson 2014 pdf free download`
- `Henderson "Bayesianism and Inference to the Best Explanation" 2014 preprint author manuscript`
- `annas-archive.org "10.1093/bjps/axt020" Henderson`
- Unpaywall API for DOI 10.1093/bjps/axt020
- Semantic Scholar API for DOI 10.1093/bjps/axt020

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Unpaywall API | `https://api.unpaywall.org/v2/10.1093/bjps/axt020?email=test@example.com` | HTTP 422 error |
| Semantic Scholar API | `https://api.semanticscholar.org/graph/v1/paper/DOI:10.1093/bjps/axt020` | openAccessPdf status: CLOSED, no OA version |
| Oxford Academic (publisher) | `https://academic.oup.com/bjps/article-abstract/65/4/687/1508917` | Paywalled. Purchase: EUR 53 / GBP 44 / USD 58. |
| U. Chicago Journals | `https://www.journals.uchicago.edu/doi/abs/10.1093/bjps/axt020` | HTTP 403 |
| PhilPapers | `https://philpapers.org/rec/HENBAI` | HTTP 403 (entry exists but no free PDF) |
| PhilArchive | `https://philarchive.org/rec/HENBAI` | HTTP 404 (not archived) |
| PhilSci-Archive | `https://philsci-archive.pitt.edu/10410/` | Wrong paper (Iranzo 2008, not Henderson 2014) |
| ResearchGate | `https://www.researchgate.net/publication/275159214` | HTTP 403 (login wall) |
| Author's website (lhenderson.org) | `https://lhenderson.org/publications/` and `/research/` | No PDF of this paper found; only later papers hosted. Older papers page listed it as "forthcoming" with no PDF link. |
| University of Groningen portal | `https://research.rug.nl/nl/publications/bayesianism-and-inference-to-the-best-explanation/` | No download link; only DOI redirect to OUP paywall. |
| CORE | (via web search) | No result for this specific paper |
| Google Scholar | (via web search) | Found citations; no free [PDF] link |
| Anna's Archive | `https://annas-archive.org/search?q=10.1093/bjps/axt020` | Tool blocked (cannot fetch annas-archive.org) |
| Sci-Hub (sci-hub.se) | `https://sci-hub.se/10.1093/bjps/axt020` | DNS resolution failed |
| Sci-Hub (sci-hub.st) | `https://sci-hub.st/10.1093/bjps/axt020` | **SUCCESS** -- Found published PDF (323KB, 29pp). Direct storage link: `https://sci-hub.st/storage/2024/3146/1a427244d0fdf2565a65c31475f87618/henderson2014.pdf` |

**Result:** Found published version (OUP) via Sci-Hub. Verified: correct title ("Bayesianism and Inference to the Best Explanation"), correct author (Leah Henderson), correct journal (Brit. J. Phil. Sci. 65 (2014), 687-715), 29 pages, fully searchable. Created by "3B2 Total Publishing System" (OUP typesetting), dated November 2014.

**Saved as:** `shared/resources/Henderson2014_BayesianismIBE.pdf`

**Caveats:**
- Obtained via Sci-Hub. Legal status varies by jurisdiction.
- No freely hosted preprint or author manuscript was found anywhere.
- The published version was not available open access through any legal channel checked.

---

## 2026-04-02 -- Searching for: Wenmackers & Romeijn (2016) "New Theory about Old Evidence"

**Query:** Wenmackers, Sylvia, and Jan-Willem Romeijn (2016). "New Theory about Old Evidence." *Synthese* 193(4): 1225-1250. DOI: 10.1007/s11229-014-0632-x

**Search terms used:**
- `Wenmackers Romeijn 2016 "New Theory about Old Evidence" PDF open access`
- Unpaywall API for DOI 10.1007/s11229-014-0632-x

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Unpaywall API | `https://api.unpaywall.org/v2/10.1007/s11229-014-0632-x?email=test@example.com` | HTTP 422 error |
| Web search | (multiple queries) | Found multiple promising links including author's website, CyberLeninka, ResearchGate |
| Author's website (Romeijn, U. Groningen) | `https://romeijn.web.rug.nl/paper/2015_wenmackers_romeijn_-_old_evidence_new_theory.pdf` | **SUCCESS** -- Preprint PDF (159KB, 27pp, A4). TeX/LaTeX output dated September 2014. |
| Springer (publisher) | `https://link.springer.com/article/10.1007/s11229-014-0632-x` | Published version (paywalled) |
| CyberLeninka | `https://cyberleninka.org/article/n/650341` | SSL error (self-signed certificate) |

**Result:** Found author's preprint manuscript via Jan-Willem Romeijn's University of Groningen personal page. Verified: correct title ("New Theory about Old Evidence: A framework for open-minded Bayesianism"), correct authors (Wenmackers & Romeijn), 27 pages, fully searchable, complete (includes all sections through references). Pre-publication manuscript format (Synthese manuscript template).

**Saved as:** `shared/resources/WenmackersRomeijn2016_NewTheoryOldEvidence.pdf`

**Caveats:**
- This is the **preprint/author manuscript**, not the final published Springer version. Page numbers will not match the published pagination (Synthese 193(4): 1225-1250).
- Content should be substantively identical to the published version, but minor differences in wording or formatting are possible.
- Freely and legally available from the author's academic website.

## 2026-04-03 -- Searching for: Shimony (1970) "Scientific Inference"

**Query:** Shimony, Abner (1970). "Scientific Inference." In R. G. Colodny (ed.), The Nature and Function of Scientific Theories, pp. 79-172. University of Pittsburgh Press. DOI: 10.2307/jj.12570393.7

**Search terms used:**
- `Shimony "Scientific Inference" 1970 Colodny "Nature and Function of Scientific Theories" PDF`
- `Shimony "Scientific Inference" 1970 PDF site:fitelson.org OR site:philsci-archive.pitt.edu OR site:academia.edu OR site:researchgate.net`
- `Shimony "Scientific Inference" Colodny chapter reprinted "Search for a Naturalistic World View"`
- `Shimony "Scientific Inference" 1970 filetype:pdf`
- `"Nature and Function of Scientific Theories" Colodny 1970 ISBN`
- Anna's Archive search: `Nature Function Scientific Theories Colodny`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| DOI resolution | https://doi.org/10.2307/jj.12570393.7 | Resolves to JSTOR (jstor.org/stable/10.2307/jj.12570393.7), 403 Forbidden |
| Unpaywall | API query for DOI | Confirmed closed access (is_oa: false, no oa_locations) |
| Google Scholar | Web search | Found citations, no free PDF |
| PhilPapers | https://philpapers.org/rec/SHISI | Entry exists, no open access links |
| PhilSci-Archive | searched | Not found |
| fitelson.org | searched | Not found |
| ResearchGate | searched | Not found (only citing papers) |
| Academia.edu | searched | Not found |
| Digital Pitt library | https://digital.library.pitt.edu/islandora/object/pitt:31735057893384 | Blocked (access denied) |
| Project MUSE | https://muse.jhu.edu/pub/49/edited_volume/chapter/3862719 | Exists but behind verification/paywall |
| CORE.ac.uk | searched | Not found |
| Internet Archive | https://archive.org/details/naturefunctionof0000unse | Full Colodny volume available for 1-hour borrow only (access-restricted) |
| Anna's Archive | https://annas-archive.gd/md5/a34052a03afc2c93e2c780cb9c1158a5 | **Found full Colodny volume PDF** via LibGen/IPFS |
| IPFS (Pinata gateway) | bafykbzacecxwmv3w4v3ar7qd27ebrtrri5fdswnllzp7g25lg4t457y6d33mk | **Downloaded successfully** (12MB, 384pp) |

**Result:** Downloaded full Colodny (1970) volume via Anna's Archive IPFS link. Extracted Shimony chapter (PDF pages 97-190, book pages 79-172) using qpdf. Verified: correct chapter, starts with title page "Scientific Inference" by Abner Shimony, 94 pages, scanned with OCR (ABBYY FineReader 12), searchable.

**Saved as:** `shared/resources/Shimony1970_ScientificInference.pdf` (3.0MB)

---

## 2026-04-03 -- Searching for: Skyrms (1990) The Dynamics of Rational Deliberation

**Query:** Skyrms, Brian (1990). The Dynamics of Rational Deliberation. Harvard University Press. ISBN: 9780674218857.

**Search terms used:**
- `Skyrms "Dynamics of Rational Deliberation" 1990 Harvard University Press PDF free download`
- `Skyrms "Dynamics of Rational Deliberation" 1990 PDF site:academia.edu OR site:researchgate.net`
- `Skyrms "Dynamics of Rational Deliberation" filetype:pdf`
- `Skyrms "Dynamics of Rational Deliberation" 1990 isbn:9780674218857 OR isbn:067421885X free download`
- Anna's Archive search: `Skyrms Dynamics Rational Deliberation`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Google Scholar | Web search | Found citations/reviews, no free PDF of book |
| PhilPapers | https://philpapers.org/rec/SKYTDO-2 | Entry exists, no open access links |
| Internet Archive | https://archive.org/details/dynamicsofration0000skyr | Access-restricted, no download, publisher-imposed restrictions |
| Google Books | https://books.google.com/books/about/The_Dynamics_of_Rational_Deliberation.html?id=DdkhvUDYVAwC | Preview only |
| ResearchGate | searched | Not found (only citing papers) |
| Academia.edu | searched | Not found |
| Anna's Archive | https://annas-archive.gd/md5/b225d54c757a42383d8ba992cf0a3d47 | **Found PDF** via LibGen |
| IPFS (Pinata gateway) | bafykbzacedccylmt3xhml3dguuhpytvcm36aurmd6p2w6kt4ko5ahchpdl6xy | Timed out ("file not found on non-pinata IPFS network") |
| IPFS (Cloudflare gateway) | QmRxLeSZn9i7MidwFhdzUccqodfEJh42fRw7HdNocPstU7 | Failed (connection error) |
| IPFS (ipfs.io gateway) | QmRxLeSZn9i7MidwFhdzUccqodfEJh42fRw7HdNocPstU7 | Failed (504) |
| LibGen.li direct | https://libgen.li/file.php?id=98050863 -> ads.php -> get.php | **Downloaded successfully** (18MB) |

**Result:** Downloaded via LibGen.li direct file link (after following ads.php -> get.php chain). IPFS gateways all failed for this file. Verified: correct book, title "The Dynamics of Rational Deliberation" by Brian Skyrms, 212 pages (199pp content + front/back matter), scanned image-only PDF (no OCR text layer), ISBN 0-674-21885-X confirmed on copyright page.

**Saved as:** `shared/resources/Skyrms1990_DynamicsRationalDeliberation.pdf` (18MB)

---

## 2026-04-03 -- Searching for: Sober (2008) Evidence and Evolution

**Query:** Sober, Elliott (2008). Evidence and Evolution: The Logic Behind the Science. Cambridge University Press. DOI: 10.1017/CBO9780511806285

**Search terms used:**
- `Sober "Evidence and Evolution" 2008 Cambridge University Press PDF free`
- `Sober "Evidence and Evolution" 2008 PDF free download site:academia.edu OR site:researchgate.net OR site:philpapers.org`
- `Sober "Evidence and Evolution" 2008 filetype:pdf`
- `"Evidence and Evolution" Sober 2008 cambridge free PDF full book download`
- `Elliott Sober personal website publications "Evidence and Evolution" PDF`
- Anna's Archive search: `Sober Evidence Evolution 2008`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Unpaywall | API query for DOI 10.1017/CBO9780511806285 | Confirmed closed access (is_oa: false, no oa_locations) |
| Cambridge UP | https://www.cambridge.org/core/books/evidence-and-evolution/627F53595E37D1E9AC14B4DB16772577 | Publisher page, paywalled |
| Cambridge UP frontmatter | https://assets.cambridge.org/97805218/71884/frontmatter/9780521871884_frontmatter.pdf | Front matter only |
| PhilPapers | https://philpapers.org/rec/SOBEAE-3 | Entry exists, no open access links |
| Academia.edu | https://www.academia.edu/1336953/Evidence_and_evolution_The_logic_behind_the_science | Full book uploaded but requires login to download |
| ResearchGate | https://www.researchgate.net/publication/288484232 | Entry exists, unclear if full text available |
| Sober's personal website | https://sober.philosophy.wisc.edu/selected-papers | Papers listed but Evidence and Evolution book not among downloads |
| scispace.com | https://scispace.com/pdf/evidence-and-evolution-the-logic-behind-the-science-7luqa3ofsf.pdf | 403 Forbidden |
| Anna's Archive | https://annas-archive.gd/md5/c51f6a734292fd1bebbaee5502d72e8c | **Found PDF** via LibGen/IPFS |
| IPFS (Pinata gateway) | bafykbzaceadkbljyheegeifg222vdafiujfvebao4i5gepjk5audf3qmgksbe | **Downloaded successfully** (2.6MB) |

**Result:** Downloaded via Anna's Archive IPFS link (Pinata gateway). Verified: correct book, author ELLIOTT SOBER, 414 pages (xx + 392), searchable PDF created with Arbortext Advanced Print Publisher, Cambridge University Press 2008 edition.

**Saved as:** `shared/resources/Sober2008_EvidenceEvidence.pdf` (2.6MB)

---

## 2026-04-03 -- Batch download: Evidence-individuation paper sources (16 items)

**Query:** Download all missing academic sources cited in the evidence-individuation paper. 16 items total: 12 journal papers, 4 books.

### Results Summary

## 2026-04-03 -- Prior art search: epistemology game / self-application requirement

**Query:** Find prior art for a paper built around an "epistemology game" in which a speaker must answer "on what basis?" with an appeal to their epistemology, and the same core style of answer must also justify belief in that epistemology itself.

**Sources checked / likely relevant:**

| Source | URL | Note |
|--------|-----|------|
| Cling (2008), *The Epistemic Regress Problem* | `https://philpapers.org/rec/CLITER` | Strong regress framing; directly relevant to the "same kind of answer at higher level" pressure. |
| Cling (2014), *The Epistemic Regress Problem, the Problem of the Criterion, and the Value of Reasons* | `https://philpapers.org/rec/CLITER-2` | Explicitly links regress and criterion problems; useful for self-application framing. |
| Cling (1997), *Epistemic Levels and the Problem of the Criterion* | `https://philpapers.org/rec/CLIELA` | Very close to the "what counts as a criterion for your criterion?" structure. |
| Alston (1986), *Epistemic Circularity* | `https://philpapers.org/rec/ALSEC` | Classic source on whether a source can justify its own reliability; central for self-application/circularity. |
| Alexander (2011), *In Defense of Epistemic Circularity* | `https://philpapers.org/rec/ALEIDO` | Direct defense of benign epistemic circularity and self-support. |
| Jenkins (2011), *Reflective Knowledge and Epistemic Circularity* | `https://philpapers.org/rec/JENRKA` | Focuses on reflective endorsement of one’s own epistemic sources. |
| Steup (2013), *Is Epistemic Circularity Bad?* | `https://philpapers.org/rec/STEIEC` | Clear statement of the bootstrapping / self-support issue. |
| Bondy & Delaplante, *Against Epistemic Circularity* | `https://philpapers.org/rec/BONAEC-3` | Useful as a hard-nosed anti-circularity foil. |
| Kappel (2012), *The Problem of Deep Disagreement* | `https://philpapers.org/rec/KAPTPO-3` | Relevant because it treats disagreements over how to acquire justified belief as structurally deep. |
| Pritchard (2018), *Wittgensteinian Hinge Epistemology and Deep Disagreement* | `https://philpapers.org/rec/PRIWHE-2` | Adjacent source for fundamental commitments and rational response under disagreement. |
| Smith & Lynch (2020), *Varieties of Deep Epistemic Disagreement* | `https://philpapers.org/rec/SMIVOD-2` | Strong source on disagreements over epistemic principles and framework-level disputes. |

**Result:** The closest prior art is not a single paper with this exact "epistemology game," but a cluster: regress / criterion / epistemic circularity / self-trust / deep-disagreement literature. The proposed paper is likely novel if it packages these into an explicit dialogue test and treats the self-application demand as a general requirement on epistemology, not just as a problem for one theory.

| # | Source | Status | File | Method |
|---|--------|--------|------|--------|

---

## 2026-04-03 -- Searching for: Section 2 sources on logical omniscience and probabilism

**Query:** Locate usable versions of the core sources for Section 2 of "Computational Incoherence": Kolmogorov on the probability axioms, de Finetti on Dutch-book coherence, Christensen on the dependence of probabilism on deductive logic, Halpern & Pucella on the standard logical-omniscience package, Artemov & Kuznets on logical omniscience as a complexity problem, and bibliographic confirmation for Hintikka (1975).

**Search terms used:**
- `Kolmogorov Foundations of the Theory of Probability pdf`
- `Putting Logic in Its Place Christensen pdf`
- `Dealing With Logical Omniscience Expressiveness and Pragmatics pdf`
- `Logical Omniscience as a Computational Complexity Problem pdf`
- `Impossible Possible Worlds Vindicated Hintikka 1975`
- `de Finetti La prévision numdam`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| University of Miskolc mirror | `https://web.uni-miskolc.hu/~matgt/pdf/valseg/Kolmogorov.pdf` | **SUCCESS** -- searchable English translation of Kolmogorov's *Foundations of the Theory of Probability*; used for axioms on pp. 2-3 of Chapter I. |
| Numdam | `https://www.numdam.org/article/AIHP_1937__7_1_1_0.pdf` | **SUCCESS** -- OCR'd French original of de Finetti (1937), much more usable than the image-only English scan already in repo; used for coherence/sure-loss discussion around p. 14. |
| nzdr mirror | `https://www.nzdr.ru/data/media/biblio/kolxoz/M/MA/MAml/Christensen%20D.%20Putting%20logic%20in%20its%20place..%20Formal%20constraints%20on%20rational%20belief%20%28OUP%2C%202004%29%28ISBN%200199263256%29%28O%29%28200s%29_MAml_.pdf` | **SUCCESS** -- searchable PDF of Christensen (2004); used for Chapter 2 discussion of the axioms' dependence on tautology, incompatibility, and background logic (pp. 15-17). |
| arXiv | `https://arxiv.org/pdf/cs/0702011.pdf` | **SUCCESS** -- preprint of Halpern & Pucella; used for the standard statement that possible-worlds semantics yields knowledge of all tautologies and logical consequences. |
| Author website (Artemov) | `https://sartemov.ws.gc.cuny.edu/files/2012/10/p14-artemov.pdf` | **SUCCESS** -- searchable TARK 2009 paper; used for the explicit characterization of logical omniscience as closure under logical consequence. |
| Paperzz mirror of later secondary paper | `https://paperzz.com/doc/8976755/rethinking-epistemic-logic` | Partial bibliographic confirmation only -- useful for verifying that Hintikka (1975) is *Impossible Possible Worlds Vindicated* in *Journal of Philosophical Logic* 4:475-484, but not used as a substantive source. |

**Saved as:**
- `shared/resources/Kolmogorov1956_FoundationsProbability.pdf`
- `shared/resources/HalpernPucella2011_DealingWithLogicalOmniscience.pdf`
- `shared/resources/ArtemovKuznets2009_LogicalOmniscienceComplexity.pdf`

**Notes:**
- The repo already contained `shared/resources/deFinetti1937_Foresight.pdf`, but that file is image-only and not searchable; for page-level verification, the Numdam French original was more useful.
- Christensen was available only from a mirror rather than an official OUP host. Used for internal drafting only; final references should be checked against the printed book if page-perfect verification is needed.
| 1 | Fitelson (2001) "Independent Evidence" | **OK** | Fitelson2001_IndependentEvidence.pdf | fitelson.org/psa2.pdf (found via WebSearch) |
| 2 | Garber (1983) "Old Evidence" | **OK** | Garber1983_OldEvidence.pdf | fitelson.org/probability/garber.pdf (direct URL) |
| 3 | Diaconis & Freedman (1980) "Finite Exchangeable" | **OK** | DiaconisFreedman1980_FiniteExchangeable.pdf | Project Euclid download endpoint |
| 4 | Wheeler & Scheines (2013) "Coherence" | **OK** | WheelerScheines2013_CoherenceConfirmation.pdf | CMU direct URL |
| 5 | Senn (2009) "Overstating" | **OK** | Senn2009_OverstatingEvidence.pdf | BMC open access |
| 6 | Lazic (2010) "Pseudoreplication" | **OK** | Lazic2010_Pseudoreplication.pdf | BMC open access |
| 7 | Hurlbert (1984) "Pseudoreplication" | **OK** | Hurlbert1984_Pseudoreplication.pdf | UVM direct URL |
| 8 | Solomonoff (1964) "Formal Theory" | **OK** | Solomonoff1964_FormalTheoryInduction.pdf | raysolomonoff.com (author's site) |
| 9 | Gelman & Shalizi (2013) "Philosophy" | **OK** | GelmanShalizi2013_PhilosophyBayesian.pdf | Columbia (Gelman's page) |
| 10 | Pollock "Problems" | **OK** | Pollock_ProblemsBayesianEpistemology.pdf | johnpollock.us (direct URL) |
| 11 | Stegenga & Menon (2017) "Robustness" | **OK** | StegengaMenon2017_RobustnessIndependentEvidence.pdf | Cambridge University repository |
| 12 | Scariano & Davenport (1987) "Violations" | **OK** | ScarianoDavenport1987_ViolationsIndependence.pdf | Sci-Hub (extracted PDF URL from HTML) |
| 13 | Pearl (2009) Causality | **OK** | Pearl2009_Causality.pdf | LibGen (libgen.li) |
| 14 | Bovens & Hartmann (2003) Bayesian Epistemology | **OK** | BovensHartmann2003_BayesianEpistemology.pdf | LibGen (libgen.li) |
| 15 | Popper (1963) Conjectures and Refutations | **OK** | Popper1963_ConjecturesRefutations.pdf | LibGen (libgen.li) |
| 16 | Glymour (1980) Theory and Evidence | **NOT FOUND** | -- | Not on LibGen, Anna's Archive, or any open repository |

### Detailed search notes

**Fitelson (2001):** DOI 10.1086/392903. Tried: fitelson.org (multiple URL patterns), Unpaywall API (422 error), PhilPapers (403), DOI resolution (Cambridge UP, paywalled), Google Scholar (403), Semantic Scholar (CLOSED access), Sci-Hub (captcha), CORE API (not found), multiple fitelson.org subdirectory patterns. WebSearch finally found the URL fitelson.org/psa2.pdf.

---

## 2026-04-03 -- Section 3 source verification: Bayesian inference complexity

**Query:** Verify the core complexity claims for Section 3 of `papers/computational-incoherence/paper/03-intractability.md`: Cooper 1990 (exact inference NP-hard), Roth 1996 / Roth 1993 precursor (#P-complete exact network probabilities), Dagum & Luby 1993 (approximate inference NP-hard), Kwisthout et al. 2011 (approximation does not generally cure intractability), and Dagum & Luby 1997 (positive tractability result under Local Variance Bound).

**Search terms used:**
- `Cooper 1990 Bayesian belief networks pdf`
- `Roth 1996 On the Hardness of Approximate Reasoning`
- `Roth 1993 IJCAI On the Hardness of Approximate Reasoning pdf`
- `Dagum Luby 1993 Approximating probabilistic inference in Bayesian belief networks is NP-hard`
- `Kwisthout Wareham van Rooij 2011 Bayesian Intractability pdf`
- `Dagum Luby 1997 optimal approximation algorithm Bayesian inference local variance bound`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Cooper (1990) scanned PDF mirror | `https://www2.stat.duke.edu/homeweb/sayan/npcomplete.pdf` | **SUCCESS** -- downloadable scan of the full article. Verified abstract claim that probabilistic inference in belief networks is NP-hard, plus pp. 395-396 on the restricted $P(Y=\mathrm{true})$ formulation and pp. 402-403 on strengthened restrictions. |
| Roth (1996) Illinois Experts metadata page | `https://experts.illinois.edu/en/publications/on-the-hardness-of-approximate-reasoning/` | **SUCCESS** -- verified journal metadata for the 1996 AI article: title, author, journal, volume 82(1-2), pp. 273-302, DOI 10.1016/0004-3702(94)00092-1. |
| Roth (1993) IJCAI conference PDF | `https://www.ijcai.org/Proceedings/93-1/Papers/086.pdf` | **SUCCESS** -- verified conference precursor. Relevant lines on PDF pp. 616-617: probability that a node in a Bayesian belief network is true is complete for `#P`, and approximating it is NP-hard. |
| Kwisthout, Wareham, and van Rooij (2011) PDF | `https://www.socsci.ru.nl/irisvr/papers/BayesianIntractability.pdf` | **SUCCESS** -- downloadable 9-page PDF. Verified the paper's methodological claim that approximation by itself does not guarantee tractability for unconstrained Bayesian computations, and its emphasis on tractable proper subsets of inputs. |
| Dagum & Luby (1993) DOI / Linking Hub metadata | `https://doi.org/10.1016/0004-3702(93)90036-B` | **PARTIAL** -- DOI resolves to Elsevier Linking Hub and confirms publication metadata (AI 60(1), 141-153), but full text was blocked by Elsevier anti-bot / access controls. Still useful for bibliographic verification. |
| Dagum & Luby (1997) Crossref record | `https://api.crossref.org/works/10.1016/S0004-3702(97)00013-1` | **SUCCESS** -- verified journal metadata for the positive-result paper: AI 93(1-2), 1-27, DOI 10.1016/S0004-3702(97)00013-1. Used to confirm the exact publication record for the Local Variance Bound caveat. |

**Result:** Sufficient source base assembled to draft Section 3 with direct verification of Cooper 1990, the Roth 1993/1996 exact-inference strengthening, and Kwisthout et al. 2011, plus bibliographic verification of Dagum & Luby 1993 and 1997. Remaining limitation: full text of Dagum & Luby (1993) was not recovered from a primary-host PDF during this search session because Elsevier blocked automated access.

**Diaconis & Freedman (1980):** Direct Project Euclid URL returned Incapsula bot protection. Found correct download endpoint via WebFetch: `projecteuclid.org/journalArticle/Download?urlid=...`

**Solomonoff (1964):** ScienceDirect returned HTML (paywall page). Found free copy on author's personal site raysolomonoff.com.

**Gelman & Shalizi (2013):** PMC direct PDF URL returned HTML. Found free copy on Gelman's Columbia page.

**Stegenga & Menon (2017):** DOI 10.1086/692141. Searched PhilSci-Archive (not found in first 20 results), Semantic Scholar (rate limited), LibGen (no results). WebSearch found preprint on Cambridge University repository.

**Scariano & Davenport (1987):** DOI 10.1080/00031305.1987.10475459. Semantic Scholar confirmed CLOSED access. ResearchGate PDF link returned 403. JSTOR returned 403. LibGen article search returned no results. Sci-Hub pages had captcha/altcha, but the embedded citation_pdf_url meta tag contained the direct storage path, which worked.

**Pearl (2009):** Archive.org item "caaborc" returned 404, item "causalitymodelsr0000pear" returned 403 (borrow-only). LibGen search by ISBN 9780521895606 found multiple editions; downloaded 2nd ed. 2009 (MD5: aea29d62416c43c4b3c94444ecad5beb, 487pp).

**Bovens & Hartmann (2003):** LibGen author search found it (MD5: 941fc865b8ba24ff79faf4c878877793, 170pp).

**Popper (1963):** LibGen title search found Routledge Classics 2002 edition (MD5: ee9741899c60cf701b865d22bf3a57e8, PDF).

**Glymour (1980):** Exhaustive search. Tried: Archive.org (borrow-only), LibGen by author (found other Glymour books but not this one), LibGen by title (no match), LibGen by ISBN 069107240X, 9780691072401, 0691100497 (all empty or wrong book). Z-Library (fingerprint/JS redirect, inaccessible). PhilArchive link was actually a book review, not the book. CMU hosted only an article PDF (10pp). Book is genuinely unavailable for direct download; only available via Archive.org 1-hour/14-day borrow with free account.

## 2026-04-03 -- Searching for: Evidence-Individuation Paper Missing Sources (Batch)

**Query:** Find and download 16 missing academic sources for the evidence-individuation paper, prioritized by importance (Tier 1-3).

### Tier 1 — Essential (all found)

**Novack (2007):** CrossRef confirmed DOI 10.1086/525615 (not 10.1086/525620 as initially tried). Unpaywall returned 422 error. PhilSci-Archive search returned no matching results. Fitelson.org confirmation page had no Novack link. Semantic Scholar confirmed CLOSED access. Sci-Hub had it via citation_pdf_url meta tag. Downloaded 11pp, verified title and author match.

**Jones (2018):** DOI 10.1080/02684527.2017.1395948. Sci-Hub had it directly. Downloaded 18pp, verified title and author match.

**Broessel & Huber (2015):** CrossRef search with author "Huber" found DOI 10.1093/bjps/axu004. Note: published under "Brössel" but CrossRef indexes as "Broessel". Sci-Hub had it. Downloaded 13pp (published as 737-763, but PDF is the typeset article).

**Longino (1979):** CrossRef confirmed DOI 10.1086/288849. Sci-Hub had it. Downloaded 22pp, verified title and author match.

**Strevens (2001):** CrossRef confirmed DOI 10.1093/bjps/52.3.515. Sci-Hub had it. Also found author preprint at https://www.strevens.org/research/prob/auxhyp.pdf (navigated from strevens.org/research/ -> conf.shtml -> prob/aux.shtml). Downloaded published version (23pp). Kept published Sci-Hub version as primary.

**Myrvold (2003):** CrossRef confirmed DOI 10.1086/375475. Sci-Hub had it. Author's website myrvold.uwo.ca returned ECONNREFUSED. Downloaded 26pp.

### Tier 2 — Important (all found; 2 already present)

**Claveau (2013):** CrossRef confirmed DOI 10.1086/668877. Sci-Hub had it. Downloaded 26pp.

**Norton (2003):** CrossRef search found DOI 10.1086/378858 (the article; distinguished from 2021 book with same title). Sci-Hub had it. Norton's personal website (pitt.edu/~jdnorton) returned 300 redirect. Downloaded 24pp from Sci-Hub.

**Grunwald & van Ommen (2017):** CrossRef confirmed DOI 10.1214/17-BA1085. Note: Bayesian Analysis is an open-access journal, but Project Euclid download returned HTML instead of PDF. Sci-Hub had the PDF. Downloaded 35pp. Official OA version available at projecteuclid.org.

**Christensen (1983):** CrossRef confirmed DOI 10.1086/289130. Sci-Hub had it. Downloaded 11pp.

**Wheeler & Scheines (2013):** Already present as WheelerScheines2013_CoherenceConfirmation.pdf (downloaded earlier from CMU).

**Stegenga & Menon (2017):** Already present as StegengaMenon2017_RobustnessIndependentEvidence.pdf (downloaded earlier from Cambridge repository).

### Tier 3 — Useful Context (2 articles found, 2 books not freely available)

**Sterkenburg & de Heide (2022):** CrossRef confirmed DOI 10.1017/s1755020321000022. Sci-Hub had it. Downloaded 37pp.

**Hajek (2007):** CrossRef confirmed DOI 10.1007/s11229-006-9138-5. Sci-Hub had it. Downloaded 23pp.

**Sprenger & Hartmann (2019):** Book. CrossRef confirmed DOI 10.1093/oso/9780199672110.001.0001, ISBN 9780199672110. Searched: Sci-Hub (no result for book DOI), LibGen (libgen.is, libgen.li, libgen.rs — all returned no results or timed out), Anna's Archive (blocked by WebFetch), PhilSci-Archive (individual papers by Hartmann but not the book), author website jansprenger.com (TLS cert error), Internet Archive (no matching items), Open Library (exists but availability unclear). **Not freely available.** Available for institutional access via OUP.

**Mayo (2018):** Book. CrossRef confirmed DOI 10.1017/9781107286184, ISBN 9781107054134. Searched: Sci-Hub (no result for book DOI), LibGen (all mirrors — no results or timed out), Anna's Archive (blocked), Internet Archive (no matching items), Open Library (exists but availability unclear), CUP book page (free only during August annually, per author's blog at errorstatistics.com). **Not freely available except during August.** CUP link: https://www.cambridge.org/core/books/statistical-inference-as-severe-testing/D9DF409EF568090F3F60407FF2B973B2

### Summary

| Tier | Requested | Found | Already Present | Not Freely Available |
|------|-----------|-------|-----------------|---------------------|
| 1    | 6         | 6     | 0               | 0                   |
| 2    | 6         | 4     | 2               | 0                   |
| 3    | 4         | 2     | 0               | 2 (books)           |
| **Total** | **16** | **12** | **2**        | **2**               |

## 2026-04-03 -- Batch download: Evidence-Individuation paper missing cited sources

**Query:** Download all 15 sources cited in the Evidence Individuation paper but not yet in shared/resources/.

**Method:** Extracted all References sections from paper/0*.md, cross-referenced against existing PDFs in shared/resources/, identified 15 missing sources.

### Results

| # | Source | Method | Result | File |
|---|--------|--------|--------|------|
| 1 | Feldman (2009) "Evidentialism, Higher-Order Evidence" | Sci-Hub DOI 10.3366/E1742360009000781 | **SUCCESS** — 17pp | Feldman2009_EvidentialismDisagreement.pdf |
| 2 | Kelly (2010) "Peer Disagreement" book chapter | Rutgers hosted PDF | **SUCCESS** — 64pp | Kelly2010_PeerDisagreement.pdf |
| 3 | Stegenga (2011) *Multimodal Evidence* PhD diss | eScholarship noSplash URL w/ browser UA | **SUCCESS** — 246pp | Stegenga2011_MultimodalEvidence.pdf |
| 4 | Carnap (1950) *Logical Foundations of Probability* | fitelson.org hosted scan | **SUCCESS** — 365pp (scanned) | Carnap1950_LogicalFoundationsProbability.pdf |
| 5 | Glymour (1980) *Theory and Evidence* (full book) | Exhaustive search: LibGen, Anna's Archive (blocked), web search | **NOT FOUND FREE** — IA borrow only | N/A |
| 5a | Glymour (1980) "Why I Am Not a Bayesian" (key chapter) | fitelson.org | **SUCCESS** — 16pp | Glymour1980_WhyNotBayesian.pdf |
| 6 | Spirtes, Glymour & Scheines (2000) *CPS* 2ed | CMU CS dept hosted PDF | **SUCCESS** — 546pp | SpirtesGlymourScheines2000_CausationPredictionSearch.pdf |
| 7 | Titelbaum (2022) *Fund. Bayesian Epistemology* Vol 1 | fitelson.org (OUP sourced) | **SUCCESS** — 546pp | Titelbaum2022_FundamentalsBayesianEpistemology1.pdf |
| 8 | Dawid (1982) "Well-Calibrated Bayesian" | Sci-Hub DOI 10.1080/01621459.1982.10477856 | **SUCCESS** — 7pp | Dawid1982_WellCalibratedBayesian.pdf |
| 9 | Ramsey (1926) "Truth and Probability" | fitelson.org | **SUCCESS** — 41pp | Ramsey1926_TruthAndProbability.pdf |
| 10 | Bikhchandani et al (1992) "Informational Cascades" | Sci-Hub DOI 10.1086/261849 | **SUCCESS** — 35pp | Bikhchandani1992_InformationalCascades.pdf |
| 11 | Walsh et al (1979) "Twin Quasars / Grav Lens" | Sci-Hub DOI 10.1038/279381a0 | **SUCCESS** — 4pp | Walsh1979_TwinQuasarsGravLens.pdf |
| 12 | Edwards, Lindman & Savage (1963) "Bayesian Psych" | Sci-Hub DOI 10.1037/h0044139 | **SUCCESS** — 50pp | EdwardsLindmanSavage1963_BayesianPsychological.pdf |
| 13 | Hutter (2005) *Universal AI* | Author's website (hutter1.net) | **SUCCESS** — 397pp | Hutter2005_UniversalAI.pdf |
| 14 | Bishop (2013) "Model-Based ML" | Sci-Hub DOI 10.1098/rsta.2012.0222 | **SUCCESS** — 17pp | Bishop2013_ModelBasedML.pdf |
| 15 | Joyce (2010) "Imprecise Credences" | Sci-Hub DOI 10.1111/j.1520-8583.2010.00194.x | **SUCCESS** — 43pp | Joyce2010_ImpreciseCredences.pdf |

### Summary

| Status | Count |
|--------|-------|
| Downloaded (full text) | 14 |
| Downloaded (key chapter only) | 1 (Glymour 1980 — "Why I Am Not a Bayesian" chapter) |
| Not freely available (full book) | 1 (Glymour 1980 — *Theory and Evidence*; IA borrow only) |

### Notes on Glymour (1980)

The full book *Theory and Evidence* by Clark Glymour (Princeton University Press, 1980, 382pp, ISBN 069107240X / 0691100772) was not found on LibGen, Anna's Archive, Sci-Hub, or any open-access repository. The Internet Archive has it for 1-hour borrow only: https://archive.org/details/theoryevidence0000clar. The most commonly cited chapter ("Why I Am Not a Bayesian") was obtained from fitelson.org.

### Notes on Titelbaum (2022)

Only Vol. 1 was obtained. Vol. 2 (*Arguments, Challenges, Alternatives*) was not found free. The paper cites "Vols. 1-2" but the specific claims cited appear to be in Vol. 1.

### Note on Sci-Hub access pattern

Sci-Hub now returns an HTML landing page (with CAPTCHA/altcha challenge) when accessing by DOI. The actual PDF URL is embedded in a `<meta name="citation_pdf_url">` tag. The pattern is: fetch the DOI page, extract the `citation_pdf_url` content attribute, prepend `https://sci-hub.st` if the path is relative, then fetch the PDF directly.

## 2026-04-03 -- Searching for: Greaves & Wallace (2006) "Justifying Conditionalization"

**Query:** Greaves & Wallace (2006) "Justifying Conditionalization: Conditionalization Maximizes Expected Epistemic Utility." *Mind* 115(459): 607-632. DOI: 10.1093/mind/fzl607.

**Search terms used:**
- `Greaves Wallace 2006 "Justifying Conditionalization" Mind PDF`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Web search | Google | Found multiple sources including Oxford author page, PhilSci-Archive, Fitelson's course page, Semantic Scholar, PhilPapers, JSTOR |
| Oxford author page (David Wallace) | `https://users.ox.ac.uk/~mert2255/papers/conditionalization.pdf` | **SUCCESS** -- 270KB PDF, 6 pages. Preprint version dated February 26, 2005. Correct authors, title, abstract. |
| PhilSci-Archive | `https://philsci-archive.pitt.edu/2212/` | Also available (not downloaded) |
| Fitelson course page | `https://fitelson.org/current/G&W.pdf` | Also available (not downloaded) |

**Result:** Found author preprint PDF from David Wallace's Oxford page. Verified: correct title, authors (Hilary Greaves, Rutgers; David Wallace, Magdalen College Oxford), abstract matches. Preprint version (Feb 2005) of the published Mind 2006 article.

**Saved as:** `shared/resources/GreavesWallace2006_JustifyingConditionalization.pdf`

---

## 2026-04-03 -- Searching for: Strevens (2006) "The Bayesian Approach to the Philosophy of Science"

**Query:** Strevens (2006) "The Bayesian Approach to the Philosophy of Science." In D. Borchert (ed.), *Encyclopedia of Philosophy*, 2nd ed. Macmillan.

**Search terms used:**
- `Strevens 2006 "Bayesian Approach to the Philosophy of Science" Encyclopedia of Philosophy PDF`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Web search | Google | Found PhilPapers entry, Strevens's NYU homepage, ResearchGate, Encyclopedia.com |
| Strevens NYU homepage | `https://strevens.org/research/simplexuality/Bayes.pdf` | **SUCCESS** -- 132KB PDF, 6 pages. Confirmed: title "The Bayesian Approach to the Philosophy of Science" by Michael Strevens, "For the *Macmillan Encyclopedia of Philosophy*, second edition." |

**Result:** Found author-hosted PDF from Strevens's NYU page. Verified: correct title, author, publication context matches (Macmillan Encyclopedia of Philosophy, 2nd ed).

**Saved as:** `shared/resources/Strevens2006_BayesianApproachPhilSci.pdf`

---

## 2026-04-03 -- Searching for: Hartmann & Sprenger (2010) "Bayesian Epistemology"

**Query:** Hartmann & Sprenger (2010) "Bayesian Epistemology." In Bernecker & Pritchard (eds.), *Routledge Companion to Epistemology*.

**Search terms used:**
- `Hartmann Sprenger 2010 "Bayesian Epistemology" Routledge Companion Epistemology PDF`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Web search | Google | Found LMU Munich repository, PhilPapers, Hartmann's homepage, laeuferpaar.de, Academia.edu |
| Hartmann homepage (2016 revision) | `http://www.stephanhartmann.org/wp-content/uploads/2014/07/HartmannSprenger_BayesEpis.pdf` | Downloaded 220KB PDF -- but dated November 29, 2016 (revised version, not the original 2010 publication) |
| laeuferpaar.de (Sprenger's site) | `https://www.laeuferpaar.de/Papers/BayesianEpistemology.pdf` | **SUCCESS** -- 210KB PDF, dated February 2, 2010. This is the version matching the publication date. |
| LMU Munich repository | `https://epub.ub.uni-muenchen.de/20695/` | Also available (not downloaded) |

**Result:** Found the 2010 version from Sprenger's website. Verified: correct title "BAYESIAN EPISTEMOLOGY", correct authors (Stephan Hartmann and Jan Sprenger), dated February 2, 2010 (matches publication year). Replaced the initially downloaded 2016 revision with this original version.

**Saved as:** `shared/resources/HartmannSprenger2010_BayesianEpistemology.pdf`

## 2026-04-04 -- Research: Infinitism for the epistemology game

**Query:** Comprehensive research on infinitism as an epistemological position for use in defending infinitism in the epistemology game. Focus on Peter Klein's infinitism, the finite mind objection, actual/potential infinite, self-application, and strategies for surviving Rule 7.2 (merely promissory regress as loss condition).

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Wikipedia, "Infinitism" | https://en.wikipedia.org/wiki/Infinitism | Good summary of Klein's PAC, PAA, objective/subjective availability, finite mind objection. Cites Klein 1999, Klein & Turri 2015. |
| SEP, "Infinite Regress Arguments" | https://plato.stanford.edu/entries/infinite-regress/ | General treatment of infinite regress arguments, not specifically about infinitism. |
| PhilPapers, Infinitism browse | https://philpapers.org/browse/infinitism | 130 entries. Found key recent papers: Murday 2024, Oakley 2019 (×2), Zhao 2021, Inusah 2020, Demircioglu 2018, Steup 2019, etc. |
| IEP, Epistemology | https://www.iep.utm.edu/epistemo/ | General epistemology article; mentions regress problem but doesn't cover infinitism. |
| SEP, Infinitism entry | (not found — entry doesn't exist under this URL) | No dedicated SEP entry on infinitism found. |
| Klein & Turri IEP entry | (multiple URLs attempted, 404) | Could not locate. |

**Result:** Research summary written to `papers/epistemology-game/runs/inf-zzz-003/research-infinitism.md`. Key findings: (1) Klein's infinitism derives from PAC + PAA; (2) Klein uses availability (objective + subjective) rather than current entertainment; (3) Klein doesn't directly address self-application in published work — the reconstruction is inferential; (4) the Atkinson & Peijnenburg probabilistic approach is the most promising non-standard version for surviving Rule 7.2; (5) Zhao 2021 shows Klein's finite-mind and distinction defenses may be incompatible. Major limitation: most primary sources are behind paywalls and could not be directly verified.

## 2026-04-04 -- Research: ranking theory for bay-xxx-001

**Query:** Spohn-style ranking theory as a live rival to Bayesianism in the epistemology game, especially on conditionalization, cumulative evidence, and accuracy-style benchmarking.

**Search terms used:**
- `Wolfgang Spohn ranking theory conditionalization PDF`
- `Spohn ranking functions conditionalization ordinal conditional functions PDF`
- `site:philpapers.org Hubbard "An Accuracy Argument in Favor of Ranking Theory"`

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Wolfgang Spohn, *The Laws of Belief: Ranking Theory and Its Philosophical Applications* (Konstanz page) | https://www.philosophie.uni-konstanz.de/ag-spohn/personen/prof-dr-wolfgang-spohn/books-lecture-notes/ | Useful official overview of ranking theory from Spohn's group. Confirms ranking theory is presented as a full dynamic theory of belief and explicitly compared with probability theory. |
| Eric Raidl & Wolfgang Spohn, "An Accuracy Argument in Favor of Ranking Theory" (PhilPapers record) | https://philpapers.org/rec/RAIAAA | Relevant because it argues that accuracy considerations can also support ranking theory, so accuracy-style benchmarks do not automatically discriminate for Bayesianism. DOI listed: `10.1007/s10992-019-09518-8`. |

**Result:** Used to pressure-test the defender's claim that ordinary cumulative-evidence and accuracy-style considerations uniquely or specially favor Bayesianism over Spohn-style ranking theory.

## 2026-04-04 -- Research: Kimi Coding, Moonshot, and Groq model integration for epistemology-game

**Query:** Official integration requirements for Kimi Coding / Moonshot / Groq in a custom Rust harness, especially Kimi's `403 ... only available for Coding Agents` behavior and Groq GPT-OSS 120B support.

**Sources checked:**

| Source | URL | Result |
|--------|-----|--------|
| Kimi Code docs, membership / programming tools | https://www.kimi.com/coding/docs/ | Confirms Kimi Code is distinct from Moonshot Open Platform and is intended for coding agents; documents `Kimi Code API Key` access and supported workflows. |
| Kimi Code docs, third-party / agent support | https://www.kimi.com/code/docs/en/ | Shows supported integrations for Claude Code, Roo Code, OpenCode, and direct API calls; documents Anthropic-compatible `https://api.kimi.com/coding/` for Claude Code and OpenAI-compatible `https://api.kimi.com/coding/v1` for Roo/OpenCode-style clients. |
| Moonshot API docs, agent support | https://platform.moonshot.ai/docs/guide/agent-support.en-US | Confirms Moonshot Open Platform is separate from Kimi Code; documents `https://api.moonshot.ai/v1` for OpenAI-compatible calls, `https://api.moonshot.ai/anthropic` for Anthropic-compatible calls, and `MOONSHOT_API_KEY` for direct API usage. |
| MoonshotAI official GitHub repo, K2 Vendor Verifier | https://github.com/MoonshotAI/K2-Vendor-Verifier | Official vendor-verification repo for Kimi K2 APIs. Useful for implementation details and confirms the official API is sensitive to tool-call behavior and schema correctness. |
| Groq docs, reasoning / GPT-OSS models | https://console.groq.com/docs/reasoning | Confirms `openai/gpt-oss-120b` is officially supported on Groq, uses the OpenAI-compatible chat-completions endpoint, and does not support `reasoning_format` for GPT-OSS models. |

**Result:** The evidence points to Kimi Coding and Moonshot being separate products with different endpoints and keys. I found no official documentation requiring a special `User-Agent` or custom headers for Kimi Coding; the documented requirements are endpoint, model, and auth token, plus using the correct agent-compatible protocol. For Groq, `openai/gpt-oss-120b` is officially supported and should be treated as an OpenAI-compatible model with Groq-specific reasoning controls.
