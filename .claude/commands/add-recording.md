---
description: Add a performance to the piano page
argument-hint: [YouTube or Vimeo link] [the line, e.g. "Composer: Work"]
---

Add a performance to `docs/piano/index.html`.

1. From $ARGUMENTS, take the YouTube or Vimeo link and the owner's line. If
   either is missing, ask for it. Use his line exactly as written (hard
   rule 1).
2. Add it to the list under "Performances" where the owner says (it is in
   the order he chose, not by date; ask if unsure):
   `<a href="LINK" target="_blank" rel="noopener">LINE</a><br>`, so it
   opens in a new tab. Drop tracking or start-time parameters
   from the link unless the owner asks to keep them. The last line in the
   list has no `<br>`.
3. No embedded players or thumbnails. Never add video files to the
   repository.
4. Update the revision date at the bottom of `docs/index.html` (see
   "Revision date" in CLAUDE.md).
5. Show the owner the change. Commit and push only when he says so.
