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
| deFinetti1937_Foresight.pdf | UCI Skyrms readings (free, no login) | https://sites.socsci.uci.edu/~bskyrms/bio/readings/bruno_definetti_subjective_probability.pdf | 4.9MB | Scanned PDF, image-only (no OCR), 65pp. English translation by Henry E. Kyburg Jr. of "La prévision: ses lois logiques, ses sources subjectives" (1937). From Kyburg & Smokler (eds), *Studies in Subjective Probability*. Springer reprint DOI: 10.1007/978-1-4612-0919-5_10 |
| Henderson2014_BayesianismIBE.pdf | Sci-Hub (sci-hub.st) | https://sci-hub.st/10.1093/bjps/axt020 | 316KB | PDF (published version, searchable, 29pp). Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *BJPS* 65(4): 687-715. DOI: 10.1093/bjps/axt020 |
| WenmackersRomeijn2016_NewTheoryOldEvidence.pdf | Author's website (Romeijn, U. Groningen; free, no login) | https://romeijn.web.rug.nl/paper/2015_wenmackers_romeijn_-_old_evidence_new_theory.pdf | 159KB | PDF (preprint manuscript, searchable, 27pp). Wenmackers, Sylvia & Jan-Willem Romeijn (2016). "New Theory about Old Evidence." *Synthese* 193(4): 1225-1250. DOI: 10.1007/s11229-014-0632-x |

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
curl -L -o deFinetti1937_Foresight.pdf "https://sites.socsci.uci.edu/~bskyrms/bio/readings/bruno_definetti_subjective_probability.pdf"
# Henderson 2014 (Sci-Hub — legal status varies by jurisdiction):
curl -L -o Henderson2014_BayesianismIBE.pdf "https://sci-hub.st/storage/2024/3146/1a427244d0fdf2565a65c31475f87618/henderson2014.pdf"
# Wenmackers & Romeijn 2016 (author preprint, free):
curl -L -o WenmackersRomeijn2016_NewTheoryOldEvidence.pdf "https://romeijn.web.rug.nl/paper/2015_wenmackers_romeijn_-_old_evidence_new_theory.pdf"
# Royall Chapter 1 only (full book not freely available):
curl -L -o Royall1997_Ch1_FirstPrinciple.pdf "http://fitelson.org/probability/royall.pdf"
# Royall 2004 chapter (different publication, same paradigm):
curl -L -o Royall2004_LikelihoodParadigmChapter.pdf "https://errorstatistics.com/wp-content/uploads/2014/08/royall_2004_likelihood_paradigm.pdf"
```

Downloaded: 2026-04-02
