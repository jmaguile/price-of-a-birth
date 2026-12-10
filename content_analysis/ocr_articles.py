"""Step 1 of the LA Times content analysis: OCR every article PDF.

Usage:  python ocr_articles.py <folder_with_pdfs> <output_folder>
Each PDF should be named by its ProQuest document ID (e.g. 158208756.pdf),
which is the number in the article's ProQuest URL (/docview/<ID>/).
Writes one UTF-8 text file per article: <output_folder>/<ID>.txt
Requires: poppler (pdftoppm) and tesseract on the PATH.
"""
import pathlib, subprocess, sys, tempfile

src, out = map(pathlib.Path, sys.argv[1:3])
out.mkdir(parents=True, exist_ok=True)
for pdf in sorted(src.glob("*.pdf")):
    target = out / f"{pdf.stem}.txt"
    if target.exists():
        continue  # never overwrite an existing transcription
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "300", "-png", str(pdf), f"{tmp}/p"], check=True)
        pages = []
        for png in sorted(pathlib.Path(tmp).glob("p-*.png")):
            text = subprocess.run(["tesseract", str(png), "-", "--psm", "3"],
                                  capture_output=True, text=True, check=True).stdout
            pages.append(text)
    target.write_text("\n\f\n".join(pages), encoding="utf-8")
    print(f"{pdf.stem}: {sum(len(p) for p in pages):,} characters")
