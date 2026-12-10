# LA Times content analysis (targeted search, 1965–1979)

Pipeline, in order:
1. Download the 96 article PDFs from ProQuest Historical Newspapers (UCSC access), each named `<ProQuest ID>.pdf`.
2. `python ocr_articles.py <pdf_folder> <txt_folder>` — OCR every PDF (pdftoppm + tesseract).
3. `python view_article.py 450 <txt_folder>/*.txt` — print each article's lead and context passages to help a human reader. Codes come from reading, not from matches.
4. `python build_coded_csv.py <txt_folder> latimes_targeted_coded_v2026-12-10.csv` — writes the coder's decisions (stored in the script) plus dates and pages parsed from each header.
5. `python analyze_coding.py latimes_targeted_coded_v2026-12-10.csv` — counts and `figure2_coded_v2026-12-10.png`.

Check: yearly totals in the coded file match ProQuest's targeted counts (0,0,0,0,0,3,1,0,8,5,5,8,24,27,15 = 96).

`reliability_sample_v2026-12-10.csv` lists a seeded 20% sample (14 of 72 unique stories) for blind recoding by a second reader.

Article texts and PDFs are not shared because they are under copyright; the ProQuest IDs let anyone with access retrieve them. Notes in the coded file are paraphrases in the coder's own words.
