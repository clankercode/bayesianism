# Resources Manifest

Downloaded reference books for citation verification. PDFs are gitignored (too large); re-download using URLs below.

| File | Source | URL | Size | Format |
|------|--------|-----|------|--------|
| Earman1992_BayesOrBust.pdf | fitelson.org (free, no login) | http://fitelson.org/confirmation/earman_bayes_or_bust.pdf | 9.3MB | Scanned PDF, searchable |
| HowsonUrbach2006_ScientificReasoning3ed.pdf | fitelson.org (free, no login) | http://fitelson.org/probability/howson_and_urbach_3rd_ed.pdf | 17MB | PDF |
| Savage1972_FoundationsOfStatistics.pdf | gwern.net (free, no login) | https://gwern.net/doc/statistics/decision/1972-savage-foundationsofstatistics.pdf | 28MB | PDF (1972 Dover reprint) |
| VanFraassen1989_LawsAndSymmetry.pdf | joelvelasco.net (free, no login) | https://joelvelasco.net/teaching/120/vanfraassen__Laws_and_Symmetry.pdf | 3.8MB | Scanned PDF |

| Jaynes2003_ProbabilityTheory.pdf | altexploit.wordpress.com (free, no login) | https://altexploit.wordpress.com/wp-content/uploads/2017/07/e-t-jaynes-probability-theory-the-logic-of-science.pdf | 6.2MB | Pre-publication manuscript PDF, searchable, 592pp (chapters 1-30 + appendices) |

## Not yet downloaded

| Book | Best available source | Notes |
|------|----------------------|-------|
| Stanford 2006 *Exceeding Our Grasp* | No free full text found; author's related papers at UCI | https://faculty.sites.uci.edu/pkylestanford/publications/ -- 25+ papers with PDF links covering the book's core arguments. Book DOI: 10.1093/0195174089.001.0001 |
| Walley 1991 *Statistical Reasoning with Imprecise Probabilities* | Sciarium (requires free registration) | https://sciarium.com/file/208171/ -- 719pp PDF, 17.35MB. Also: Internet Archive borrow at https://archive.org/details/statisticalreaso0000wall |

## Download script

```bash
cd resources/
curl -L -o Earman1992_BayesOrBust.pdf "http://fitelson.org/confirmation/earman_bayes_or_bust.pdf"
curl -L -o HowsonUrbach2006_ScientificReasoning3ed.pdf "http://fitelson.org/probability/howson_and_urbach_3rd_ed.pdf"
curl -L -o Savage1972_FoundationsOfStatistics.pdf "https://gwern.net/doc/statistics/decision/1972-savage-foundationsofstatistics.pdf"
curl -L -o VanFraassen1989_LawsAndSymmetry.pdf "https://joelvelasco.net/teaching/120/vanfraassen__Laws_and_Symmetry.pdf"
curl -L -o Jaynes2003_ProbabilityTheory.pdf "https://altexploit.wordpress.com/wp-content/uploads/2017/07/e-t-jaynes-probability-theory-the-logic-of-science.pdf"
```

Downloaded: 2026-04-02
