---
description: Turn an essay the owner wrote into a page on the site, without changing a word
argument-hint: [path to the essay's .md or .txt export, or paste the essay after the command]
---

Turn the owner's essay into an essay page. Hard rule 1 in CLAUDE.md applies
in full: you add markup only. Never add, remove, reorder or correct a word or
a punctuation mark, even an obvious typo. List anything that looks like a
typo for the owner and leave it as written.

1. Get the essay from $ARGUMENTS: a file path or pasted text. If there is
   neither, ask the owner to export the Google Doc with File > Download >
   Markdown (.md) and give you the file. That keeps italics, links and
   footnotes. If he pastes text instead, save it to a scratch file outside
   the repo so the checker in step 6 has a source.
2. Ask for anything you need that the essay does not state: which Op. and
   No. (or WoO and number, for a free-form essay outside any series; see
   "Catalogue scheme" in CLAUDE.md), the title, the date (or "Draft."), and his tempo marking if he wants
   one. Read `docs/writing/index.html` to see
   the existing entries.
3. Create `docs/op<N>/no<N>/index.html` (or `docs/woo/no<N>/index.html`), copying the structure of
   `templates/essay.html` and following "Essay page" in CLAUDE.md. Put the body
   and the notes between `<!-- essay -->` and `<!-- /essay -->`.
4. Markup only: each paragraph in `<p>`; italics `<i>`; bold `<b>`; links
   `<a href>`; quotations `<blockquote>`; footnotes as `[n]` links to
   numbered notes at the bottom. Escape `&`, `<` and `>` as entities. The
   deal table (Op. 1 only) gets only figures the owner supplied with a
   source; every other value stays "...".
5. In `docs/writing/index.html`, add or link this entry in the Op. list format
   from CLAUDE.md, replacing the "..." placeholder if it is still there.
   Change nothing else. Confirm the Op. description text with the owner;
   never write it yourself.
6. Run `python3 tools/check_verbatim.py <source file> docs/op<N>/no<N>/index.html`.
   Fix the markup until it passes. The only acceptable differences are
   source notes the owner supplied separately, and you must name them.
6a. Update the revision date at the bottom of `docs/index.html` (see
   "Revision date" in CLAUDE.md).
7. Tell the owner which files changed, any suspected typos, and anything
   left as "...". Offer a local preview: `python3 -m http.server -d docs`,
   then http://localhost:8000/op<N>/no<N>/.
   Commit and push only when he says so.
