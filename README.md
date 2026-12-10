# The Price of a Birth

Reproducible data and code for **"The Price of a Birth: Who Paid for Coerced Sterilization at LAC-USC?"** by Jeremy Aguilera (LALS 176: Reproductive Futures, University of California, Santa Cruz, December 2026).

## Research question

Did the economic "cost" argument used to justify sterilizing Mexican-origin women at Los Angeles County–USC Medical Center in the 1970s hold up, and who actually paid for, and benefited from, these sterilizations?

The paper tests the cost argument against the period's own records by lining up three kinds of evidence on a 1965–1979 timeline:

1. **Federal funding** for family planning and sterilization
2. **Public discourse** framing Mexican women's births as a public cost (Google Books and the *Los Angeles Times*, following Leo Chavez's method of reading media discourse)
3. **Welfare data** from the 1970s on who actually received public assistance

## Files

| File | What it holds |
|---|---|
| `price_of_a_birth_analysis.ipynb` | One notebook cell that downloads the Ngram data, reads the two CSVs, prints every number used in the paper, and saves Figures 1 and 2 |
| `provenance_fiscal.csv` | Every fiscal and welfare figure used in the paper, one row per figure, with year, scope, source and page, and whether the source dates from the 1970s |
| `latimes_counts_1965_1979.csv` | Yearly *Los Angeles Times* article counts from ProQuest Historical Newspapers for two searches and their baselines |
| `requirements.txt` | Python packages needed |

## How to reproduce

```bash
pip install -r requirements.txt
jupyter notebook price_of_a_birth_analysis.ipynb
```

Run the cell from this folder. It writes `ngram_1960_1985_v2026-12-10.csv`, `figure1_ngram_v2026-12-10.png` and `figure2_latimes_v2026-12-10.png`. Each printed number is followed by a comment giving the value reported in the paper.

## Data sources and methods

**Google Books Ngram (Figure 1).** English 2019 corpus, 1960–1985, no smoothing, for *population explosion*, *welfare mothers*, *illegal aliens* and *sterilization abuse*, converted to occurrences per million words. The notebook downloads these values directly.

**Los Angeles Times (Figure 2).** ProQuest Historical Newspapers: Los Angeles Times (1881–2002), accessed through the UC Santa Cruz Library on December 10, 2026.

- Broad search, counted with the sidebar publication-date filter:
  `("illegal alien*" OR Mexican) AND (birth* OR babies OR "birth rate") AND (taxpayer* OR cost* OR welfare)`
- Targeted search, counted with a year limit in the search string:
  `("illegal alien*" OR undocumented) AND (birth* OR babies OR pregnan*) AND (taxpayer* OR welfare) AND YR(year)`
- Each search is divided by a baseline count of articles matching `Mexican`, collected the same way as that search.
- Every set of 15 yearly counts sums exactly to ProQuest's 1965–1979 total (3,914 and 66,495 for the broad search; 96 and 64,318 for the targeted search). The notebook checks this with `assert` statements.

The broad search is noisy: many matches are travel, food, or birth-control stories that mention "cost". The paper reports it, explains the noise, and uses the targeted search as its main measure. ProQuest counts include articles marked as duplicates (the same story in more than one edition); baselines include them in the same way.

**Fiscal and welfare figures (Table 1 and Background).** Gutiérrez (2008), *Fertile Matters*, p. 37; Napili (2018), CRS Report R45181, Table 1 (Title X appropriations); Hernández (1976), *Chicano Law Review*; U.S. General Accounting Office (1977), *Impact of Illegal Aliens on Public Assistance Programs* (GGD-78-20). Page numbers are in `provenance_fiscal.csv`.

## Limits

These counts show **timing**, not cause. Google Books measures published books rather than newspapers, and keyword counts measure how often language appears, not who read it. Neither can show that any physician acted because of a phrase.

## Citation

Aguilera, J. (2026). *The price of a birth: Who paid for coerced sterilization at LAC-USC?* [Unpublished paper]. LALS 176, University of California, Santa Cruz.
