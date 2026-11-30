 Daniel Liu personal site

Personal website for Daniel Liu, an investor and professional pianist.
Readers are startup founders, investors and the wider SF tech community.
The site carries his writing on startups and investing, his piano recordings,
and later his coding projects.

This file records what was agreed in the planning conversation. Where
something was discussed but not agreed, it is listed under "Open decisions".
Do not treat those as decided.

## Hard rules

1. **Never write or edit the site's prose.** The site states that every
   sentence was written by the owner without AI. You build structure and
   markup only. Where text is needed and the owner has not supplied it, leave
   the existing placeholder and add an HTML comment:
   `<!-- TODO(owner): write this in your own words -->`. Do not draft,
   rephrase, tighten or "improve" bios, essays, captions or statements, even
   if asked for "a first pass". Say that this rule exists and ask the owner
   to confirm before breaking it.
2. **Plain HTML only.** No frameworks, no build step, no JavaScript, no web
   fonts, no CSS files. Hand-written `.html` files that work when opened
   directly in a browser.
3. **No ornamentation.** No headings styled as headers, no rules, boxes,
   cards, icons, images used as decoration, colour, or animation. The
   reference is danluu.com: the page should look like unstyled HTML.
4. **Ask before adding anything from "Open decisions".**
5. **The repository is public.** Never commit unpublished essays, drafts,
   video or audio files, or anything private.
6. Commit and push only when asked.

## How the owner works

The owner writes essays in Google Docs and does not write HTML. Claude Code
does the markup.

- `/publish-essay` turns an exported essay (File > Download > Markdown) into
  `docs/op<N>/no<N>.html` and links it from the homepage, word for word.
- `/add-recording` adds a YouTube or Vimeo recording to the piano page.
- `tools/check_verbatim.py` checks that a page's essay text matches the
  source exactly. It is a check, not a build step, and it lives outside
  `docs/`, so it is never served.

## Look

- White background, black text, the browser's default serif (Times New
  Roman) at the default size.
- Default link colours: blue unvisited, purple visited, underlined.
- Left-aligned at the top-left of the window with the browser's default
  margins. Nothing is centred.
- The only CSS on the whole site is one rule that caps line length:
  `body{max-width:45em}`. Put it in a `<style>` tag in each page's head.
- Page titles are bold text at body size (`<b>`), not `<h1>`. There are no
  section headings on the homepage.
- Every page needs `<meta name="viewport" content="width=device-width, initial-scale=1">`
  so it is readable on a phone. This does not change the look on desktop.

An earlier version with a styled serif, section headers and boxed tables was
rejected because it looked like a template. Do not drift back toward it.

## Catalogue scheme (agreed)

Writing is numbered like a composer's catalogue.

- **Op.** is a series. **No.** is one essay within it.
- Op. 1: "Hero investments", the fund-defining investments in venture,
  one investment per entry.
- Op. 2: deep dives, one startup or one category of startups per entry.
- Published entries are links. Unpublished entries are plain text followed by
  "(forthcoming)".
- The three Op. 1 titles in the reference below (Accel and Facebook, Sequoia
  and WhatsApp, Benchmark and eBay) are examples, not the owner's choices.
  Ask which entries he wants before publishing.

## Files

The site lives in `docs/`; GitHub Pages serves only that folder, so this
file stays off the live site. Paths below are relative to `docs/`.

```
index.html          homepage
human.html          the authorship statement
piano.html          recordings
op1/no1.html        essays: one file per entry, op<N>/no<N>.html
404.html            plain "Not found" line and a link home
CNAME               the custom domain, one line (see Hosting)
.nojekyll           empty file, so GitHub Pages serves the files as they are
```

Every page other than the homepage starts with a link back to `index.html`
whose text is the owner's name, and ends with the link `human`.

## Reference: index.html

Reproduce this structure. All visible text is placeholder until the owner
rewrites it (rule 1).

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Daniel Liu</title>
<style>body{max-width:45em}</style>
</head>
<body>
<p><b>Daniel Liu</b></p>

<p>Human.</p>

<p>Op. 1. Hero investments. The fund-defining investments in venture, one per entry.</p>
<p style="margin-left:40px">
No. 1 &nbsp;<a href="op1/no1.html">Accel and Facebook</a><br>
No. 2 &nbsp;Sequoia and WhatsApp (forthcoming)<br>
No. 3 &nbsp;Benchmark and eBay (forthcoming)
</p>

<p>Op. 2. Deep dives. One startup or one category of startups per entry.</p>
<p style="margin-left:40px">
No. 1 &nbsp;(forthcoming)
</p>

<p>Piano. I am a professional pianist. <a href="piano.html">Recordings</a>.</p>

<p><a href="mailto:TODO">email</a></p>

<p><a href="human.html">human</a></p>
</body>
</html>
```

## Essay page (op<N>/no<N>.html)

In this order, as plain paragraphs:

1. Link home (owner's name).
2. Title in bold at body size.
3. One line: "Op. 1, No. 1." plus the date, or "Draft."
4. For Op. 1 entries only, a borderless two-column table of deal facts:
   Firm, Company, Round and year, Check, Ownership at entry, Fund size,
   Outcome, Fund returned. No borders, no header row. Leave a value as "..."
   until the owner supplies it with a source. Never fill in figures yourself.
5. Body paragraphs. Quotations use `<blockquote>`.
6. Footnotes are numbered links in the text (`[1]`) pointing to numbered
   notes at the bottom of the page. Every figure in the table gets a note
   with its source.
7. A line with a link to all writing and the next entry.
8. The `human` link.

## Piano page (piano.html)

- Mostly video, very little text. The owner said performance should carry
  this page, not writing.
- Each recording: one line of text (piece, venue, year, supplied by the
  owner), then the embedded video.
- Videos are hosted on YouTube or Vimeo and embedded with their standard
  embed code. Never put video files in the repository.
- A "Bookings:" line with the email link, then the `human` link.

## Human page (human.html)

A short statement that the owner wrote the site's text himself and that the
HTML was built with AI help. The current wording was drafted by an AI as a
placeholder. The owner must replace it with his own words before launch. The
scope has to stay accurate: the claim covers the prose, not the code.

## Hosting and domain

- Host on GitHub Pages from the `/docs` folder of the `main` branch of a
  public repository.
- Domain: `dnliu.com`, registered at Porkbun. Verified on GitHub. DNS
  records and `docs/CNAME` are in place.
- Repository side (you can do this): create `CNAME` containing only the
  domain, for example `dliu.co`. Add `.nojekyll`.
- Registrar side (the owner does this in his registrar's DNS settings):
  - Four `A` records on the bare domain (host `@`):
    `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
  - One `CNAME` record, host `www`, pointing to `<github-username>.github.io`
  - Remove any parking or forwarding records the registrar added by default.
- Then in the repository: Settings, Pages, set the custom domain, wait for
  the DNS check to pass, and tick "Enforce HTTPS". That option can take up to
  24 hours to become available.
- Check the record values against GitHub's current documentation before
  giving them to the owner:
  https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

## Open decisions (discussed, not agreed: ask first)

- **The line under the name.** It currently reads "Human." at the owner's
  suggestion. The alternative discussed was a specific line only he could
  write. Not settled.
- **Debussy-style end titles.** Each essay closes with a second title in
  parentheses after an ellipsis, as in the Préludes.
- **Dedications.** An essay opens with "to [name]".
- **Incipits.** The homepage list shows each essay's date, title and first
  sentence.
- **A recording on the homepage** instead of only a link to the piano page.
- **Fixed size for Op. 1**, for example six entries, so the opus is a closed
  set.
- **WoO section** ("works without opus") for coding projects and pieces
  outside a series.
- **A "things I believe" list, an annual letter, a /now page.**
- **French tempo markings** as per-essay metadata.

## Decided against

- A projects section before there are two or three projects to list.
- Tags, categories, archives by date, or anything that implies volume.
- Music notation or other images as decoration.
- A prominent "no AI" badge or preface. The statement stays a quiet link.

## Before launch

- No placeholder text or `TODO(owner)` comment remains.
- The human statement is in the owner's own words.
- Every figure in an essay table has a source note.
- The email link has a real address.
- The site loads at the custom domain over HTTPS, with and without `www`.
- Pages read correctly on a phone.