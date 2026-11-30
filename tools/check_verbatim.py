"""Check that an essay page has exactly the owner's words.

Usage: python3 tools/check_verbatim.py SOURCE.md docs/op1/no1.html

Compares the words and punctuation of the source (a Markdown or plain-text
export) with the text between <!-- essay --> and <!-- /essay --> in the page.
Formatting is ignored; any added, missing or changed word is reported.
"""
import difflib, html, re, sys

def words(text):
    text = re.sub(r"\[\^?\d+\]:?", " ", text)          # footnote markers
    return re.findall(r"[\w'’]+|[^\w\s]", text)

def from_markdown(s):
    lines = s.splitlines()
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].lstrip().startswith("# "):
        lines.pop(0)                                    # the title line only
    s = "\n".join(lines)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)         # images
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)      # links -> text
    s = re.sub(r"^\s*(#+|>+|[-*+]\s|\d+[.)]\s)\s*", "", s, flags=re.M)  # headings, quotes, list markers
    s = re.sub(r"\\(.)", r"\1", s)                      # escapes
    s = re.sub(r"(\*\*|\*|__|(?<!\w)_|_(?!\w))", "", s) # emphasis
    return s

def from_html(s):
    m = re.search(r"<!--\s*essay\s*-->(.*?)<!--\s*/essay\s*-->", s, re.S)
    if not m:
        sys.exit("No <!-- essay --> ... <!-- /essay --> markers in the page.")
    s = re.sub(r"<!--.*?-->", " ", m.group(1), flags=re.S)
    s = re.sub(r"<sup>.*?</sup>", " ", s, flags=re.S)        # footnote refs
    s = re.sub(r"<a[^>]*>\[return\]</a>", " ", s)           # note back-links
    s = re.sub(r"<[^>]+>", " ", s)
    return html.unescape(s)

src = words(from_markdown(open(sys.argv[1], encoding="utf-8").read()))
page = words(from_html(open(sys.argv[2], encoding="utf-8").read()))
problems = 0
for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, src, page, autojunk=False).get_opcodes():
    if op == "equal":
        continue
    problems += 1
    ctx = " ".join(src[max(0, a1 - 6):a1])
    print(f"{op}: source '{' '.join(src[a1:a2])}' -> page '{' '.join(page[b1:b2])}'  (after: ...{ctx})")
if problems:
    sys.exit(f"{problems} difference(s). The page must match the source word for word.")
print(f"OK: {len(src)} words and marks match the source exactly.")
