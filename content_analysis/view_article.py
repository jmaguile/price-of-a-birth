"""Print an article's lead plus short context windows for human reading/coding.
The windows only help a human reader find the passages about births, costs,
and welfare; the coding decision is made by reading, not by the match."""
import re, sys, pathlib
TERMS = r"(birth|babies|baby|pregnan|welfare|taxpayer|medi-?cal|cost|hospital|sterili|citizen child|anchor)"
for p in sys.argv[2:]:
    t = re.sub(r"[ \t]+", " ", pathlib.Path(p).read_text(errors="ignore"))
    t = re.sub(r"\n{2,}", "\n", t)
    n = int(sys.argv[1])
    print(f"===== {pathlib.Path(p).stem}  ({len(t):,} chars)")
    print(t[:n].replace("\n", " "))
    spans, last = [], -10**9
    for m in re.finditer(TERMS, t, re.I):
        if m.start() < n or m.start() - last < 500: continue
        last = m.start(); spans.append(t[max(0, m.start()-170): m.start()+170].replace("\n", " "))
        if len(spans) >= 3: break
    for s in spans: print("  ..." + s + "...")
