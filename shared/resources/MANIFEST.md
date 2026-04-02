# Resources Manifest

Downloaded reference books for citation verification. PDFs are gitignored (too large); re-download using URLs below.

| File | Source | URL | Size | Format |
|------|--------|-----|------|--------|
| Earman1992_BayesOrBust.pdf | fitelson.org (free, no login) | http://fitelson.org/confirmation/earman_bayes_or_bust.pdf | 9.3MB | Scanned PDF, searchable |
| HowsonUrbach2006_ScientificReasoning3ed.pdf | fitelson.org (free, no login) | http://fitelson.org/probability/howson_and_urbach_3rd_ed.pdf | 17MB | PDF |
| Savage1972_FoundationsOfStatistics.pdf | gwern.net (free, no login) | https://gwern.net/doc/statistics/decision/1972-savage-foundationsofstatistics.pdf | 28MB | PDF (1972 Dover reprint) |
| VanFraassen1989_LawsAndSymmetry.pdf | joelvelasco.net (free, no login) | https://joelvelasco.net/teaching/120/vanfraassen__Laws_and_Symmetry.pdf | 3.8MB | Scanned PDF |

| Jaynes2003_ProbabilityTheory.pdf | altexploit.wordpress.com (free, no login) | https://altexploit.wordpress.com/wp-content/uploads/2017/07/e-t-jaynes-probability-theory-the-logic-of-science.pdf | 6.2MB | Pre-publication manuscript PDF, searchable, 592pp (chapters 1-30 + appendices) |

| Stanford2006_ExceedingOurGrasp.pdf | Anna's Archive / LibGen via IPFS (no login) | https://gateway.pinata.cloud/ipfs/bafykbzacebfgq6u4bobhtelkilglknd3cjurcqwap77spcdmxu5bwz2fczjqa | 2.1MB | PDF (searchable, 249pp, paperback edition ISBN 978-0-19-975153-2) |
| Walley1991_StatisticalReasoningImprecise.pdf | Anna's Archive / LibGen via IPFS (no login) | https://gateway.pinata.cloud/ipfs/bafykbzacec5x3vcvugmxjxzj6vsrc4c47wvjwrgvunbt6loexftalrftbuueo | 17.4MB | PDF (scanned OCR, 719pp, Springer reprint DOI 10.1007/978-1-4899-3472-7) |

## Not yet downloaded (no freely accessible full copy found)

| Book | Status | Best Available Option | Notes |
|------|--------|-----------------------|-------|
| Royall1997_StatisticalEvidence.pdf | **Full book not found free** | Internet Archive 1-hour borrow (free IA account required): https://archive.org/details/statisticalevide0000roya | LCP-protected PDF, 11.5MB, 191pp. Direct download not possible — IA browser only. |

### Royall (1997) — partial/related resources available free

| File | Source | URL | Size | Format |
|------|--------|-----|------|--------|
| Royall1997_Ch1_FirstPrinciple.pdf | fitelson.org (free, no login) | http://fitelson.org/probability/royall.pdf | 444KB | Scanned PDF, Chapter 1 only |
| Royall2004_LikelihoodParadigmChapter.pdf | errorstatistics.com (free, no login) | https://errorstatistics.com/wp-content/uploads/2014/08/royall_2004_likelihood_paradigm.pdf | >10MB | PDF, Royall's chapter in Taper & Lele (2004) |

See full search log at: `paper/BOOK-SOURCES-royall.md`

## Download script

```bash
cd resources/
curl -L -o Earman1992_BayesOrBust.pdf "http://fitelson.org/confirmation/earman_bayes_or_bust.pdf"
curl -L -o HowsonUrbach2006_ScientificReasoning3ed.pdf "http://fitelson.org/probability/howson_and_urbach_3rd_ed.pdf"
curl -L -o Savage1972_FoundationsOfStatistics.pdf "https://gwern.net/doc/statistics/decision/1972-savage-foundationsofstatistics.pdf"
curl -L -o VanFraassen1989_LawsAndSymmetry.pdf "https://joelvelasco.net/teaching/120/vanfraassen__Laws_and_Symmetry.pdf"
curl -L -o Jaynes2003_ProbabilityTheory.pdf "https://altexploit.wordpress.com/wp-content/uploads/2017/07/e-t-jaynes-probability-theory-the-logic-of-science.pdf"
curl -L -o Stanford2006_ExceedingOurGrasp.pdf "https://gateway.pinata.cloud/ipfs/bafykbzacebfgq6u4bobhtelkilglknd3cjurcqwap77spcdmxu5bwz2fczjqa"
curl -L -o Walley1991_StatisticalReasoningImprecise.pdf "https://gateway.pinata.cloud/ipfs/bafykbzacec5x3vcvugmxjxzj6vsrc4c47wvjwrgvunbt6loexftalrftbuueo"
# Royall Chapter 1 only (full book not freely available):
curl -L -o Royall1997_Ch1_FirstPrinciple.pdf "http://fitelson.org/probability/royall.pdf"
# Royall 2004 chapter (different publication, same paradigm):
curl -L -o Royall2004_LikelihoodParadigmChapter.pdf "https://errorstatistics.com/wp-content/uploads/2014/08/royall_2004_likelihood_paradigm.pdf"
```

Downloaded: 2026-04-02
