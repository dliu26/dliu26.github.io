---
description: Add a recording to the piano page
argument-hint: [YouTube or Vimeo link] [piece, venue, year in the owner's words]
---

Add a recording to `docs/piano.html`.

1. From $ARGUMENTS, take the YouTube or Vimeo link and the owner's line
   (piece, venue, year). If either is missing, ask for it. Use his line
   exactly as written (hard rule 1).
2. Turn the link into the service's standard embed code:
   - YouTube: `<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/VIDEO_ID" title="LINE" allowfullscreen></iframe>`
   - Vimeo: `<iframe width="560" height="315" src="https://player.vimeo.com/video/VIDEO_ID" title="LINE" allowfullscreen></iframe>`
   Add `style="max-width:100%"` so it fits on a phone.
3. Put `<p>LINE</p>` and then the iframe above the "Bookings:" line, newest
   first unless the owner says otherwise. If an empty placeholder block with
   a `TODO(owner)` comment is still there, replace it.
4. Never add video files to the repository.
5. Show the owner the change. Commit and push only when he says so.
