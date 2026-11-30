---
description: Add a recording to the piano page
argument-hint: [YouTube or Vimeo link] [piece, venue, year in the owner's words]
---

Add a recording to `docs/piano/index.html`.

1. From $ARGUMENTS, take the YouTube or Vimeo link and the owner's line
   (piece, venue, year). If either is missing, ask for it. Use his line
   exactly as written (hard rule 1).
2. Turn the link into the service's standard embed code:
   - YouTube: `<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/VIDEO_ID" title="LINE" style="border:0;max-width:100%;height:auto;aspect-ratio:16/9" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`
   - Vimeo: `<iframe width="560" height="315" src="https://player.vimeo.com/video/VIDEO_ID" title="LINE" style="border:0;max-width:100%;height:auto;aspect-ratio:16/9" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`
   The style keeps it 16:9 and lets it shrink to fit a phone. If the link has a
   start time (`&t=1968s` or `?t=1968`), keep it: `?start=1968` on YouTube,
   `#t=1968s` on Vimeo.
3. Put `<p>LINE</p>` and then the iframe after the page title and above
   "Repertoire", newest first unless the owner says otherwise.
4. Never add video files to the repository.
5. Show the owner the change. Commit and push only when he says so.
