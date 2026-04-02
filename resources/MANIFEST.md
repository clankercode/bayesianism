# Resources Manifest

Downloaded reference books for citation verification. PDFs are gitignored (too large); re-download using URLs below.

| File | Source | URL | Size | Format |
|------|--------|-----|------|--------|
| Earman1992_BayesOrBust.pdf | fitelson.org (free, no login) | http://fitelson.org/confirmation/earman_bayes_or_bust.pdf | 9.3MB | Scanned PDF, searchable |
| HowsonUrbach2006_ScientificReasoning3ed.pdf | fitelson.org (free, no login) | http://fitelson.org/probability/howson_and_urbach_3rd_ed.pdf | 17MB | PDF |
| Savage1972_FoundationsOfStatistics.pdf | gwern.net (free, no login) | https://gwern.net/doc/statistics/decision/1972-savage-foundationsofstatistics.pdf | 28MB | PDF (1972 Dover reprint) |
| VanFraassen1989_LawsAndSymmetry.pdf | joelvelasco.net (free, no login) | https://joelvelasco.net/teaching/120/vanfraassen__Laws_and_Symmetry.pdf | 3.8MB | Scanned PDF |

## Not yet downloaded

| Book | Best available source | Notes |
|------|----------------------|-------|
| Jaynes 2003 *Probability Theory* | Internet Archive (borrow, login required) | https://archive.org/details/probabilitytheor0000jayn — partial draft at bayes.wustl.edu/etj/prob/book.pdf (first ~3 chapters only) |
| Stanford 2006 *Exceeding Our Grasp* | No free full text found | Google Books preview: https://books.google.com/books/about/Exceeding_Our_Grasp.html?id=Znw8DwAAQBAJ |
| Walley 1991 *Statistical Reasoning with Imprecise Probabilities* | Internet Archive (borrow, login required) | https://archive.org/details/statisticalreaso0000wall |

## Download script

```bash
cd resources/
curl -L -o Earman1992_BayesOrBust.pdf "http://fitelson.org/confirmation/earman_bayes_or_bust.pdf"
curl -L -o HowsonUrbach2006_ScientificReasoning3ed.pdf "http://fitelson.org/probability/howson_and_urbach_3rd_ed.pdf"
curl -L -o Savage1972_FoundationsOfStatistics.pdf "https://gwern.net/doc/statistics/decision/1972-savage-foundationsofstatistics.pdf"
curl -L -o VanFraassen1989_LawsAndSymmetry.pdf "https://joelvelasco.net/teaching/120/vanfraassen__Laws_and_Symmetry.pdf"
```

Downloaded: 2026-04-02
