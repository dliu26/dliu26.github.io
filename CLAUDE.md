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
   fonts, no CSS files. Hand-written `.html` files. Clean URLs like danluu.com: each
   page is a folder with an `index.html` (`docs/writing/index.html` is
   served at `dnliu.com/writing/`), and links are root-relative (`/`,
   `/writing/`). Never link to a `.html` file. To preview locally, run
   `python3 -m http.server -d docs` and open http://localhost:8000.
3. **No ornamentation.** No headings styled as headers, no rules, boxes,
   cards, icons, images used as decoration, colour, or animation. (Two
   exceptions the owner chose: the `<hr>` under an essay's title, as on
   danluu.com, and the `<hr>` above email and linkedin on the homepage.) The
   reference is danluu.com: the page should look like unstyled HTML.
4. **Ask before adding anything from "Open decisions".**
5. **The repository is public.** Never commit unpublished essays, drafts,
   video or audio files, or anything private.
6. Commit and push only when asked.

## How the owner works

The owner writes essays in Google Docs and does not write HTML. Claude Code
does the markup.

- `/publish-essay` turns an exported essay (File > Download > Markdown) into
  `docs/op<N>/no<N>/index.html` and links it from `/writing/`, word for word.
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
- **WoO** ("works without opus", agreed Nov 2026): free-form essays that
  belong to no series. Numbered WoO 1, WoO 2, ...; files at
  `woo/no<N>/index.html` (`/woo/no1/`). Listed on `/writing/` after the
  Op. lists, under a plain "WoO" line, as `WoO 1 &nbsp;<a href="/woo/no1/">Title</a>`.
  Their pages say "WoO 1." plus the date in place of "Op. 1, No. 1." and
  have no deal table.
- Published entries are links. Unpublished entries are plain text followed by
  "(forthcoming)".
- The three Op. 1 titles in the reference below (Accel and Facebook, Sequoia
  and WhatsApp, Benchmark and eBay) are examples, not the owner's choices.
  Ask which entries he wants before publishing.

## Files

The site lives in `docs/`; GitHub Pages serves only that folder, so this
file stays off the live site. Paths below are relative to `docs/`.

```
index.html          homepage: name, "Human. Based in San Francisco.", "Analyst at Qatalyst Partners.", links to writing, piano, reading, commonplace; then a quote the owner chose (italic, no source); then a footer pinned to the bottom of the screen: an `<hr>` line, email, linkedin, the revision date
writing/index.html  /writing/  the Op. lists
piano/index.html    /piano/    recordings
reading/index.html  /reading/ what the owner is reading
commonplace/index.html/commonplace/ whatever the owner is thinking about
op<N>/no<N>/index.html/op<N>/no<N>/  one essay, built from
                    `templates/essay.html` (outside docs/, never served)
404.html            link home, then only "– personne." (from the Scarbo epigraph)
CNAME               the custom domain, one line (see Hosting)
.nojekyll           empty file, so GitHub Pages serves the files as they are
```

Every page other than the homepage starts with a link back to `/`
whose text is the owner's name. There is no `human` link or page: the owner
removed them (Nov 2026). Do not add them back unless he asks.

## Revision date

The homepage ends with `<p>rev. D.M.YYYY</p>`, the day in digits and the
month in lowercase Roman numerals (29 November 2026 is `rev. 29.xi.2026`).
Whenever a commit changes anything in `docs/`, set it to that day's date
(owner's time zone, America/New_York) in the same commit.

## Reference: index.html

The owner chose this homepage (Nov 2026). Keep it this short. Head style:
`body{max-width:45em;margin:0 8px;display:flex;flex-direction:column;min-height:100vh;min-height:100svh}footer{margin-top:auto}`

```html
<main>
<p><b>Daniel Liu</b></p>

<p>Human. Based in San Francisco.</p>

<p>Analyst at Qatalyst Partners.</p>

<p>
<a href="/writing/">writing</a><br>
<a href="/piano/">piano</a><br>
<a href="/reading/">reading</a><br>
<a href="/commonplace/">commonplace</a>
</p>

<blockquote lang="fr"><i>Il ne put comprendre par où il s'était introduit, par où il s'était évadé.</i></blockquote>
</main>

<footer>
<hr>

<p>
<a href="mailto:danielliu092@gmail.com">email</a><br>
<a href="https://www.linkedin.com/in/danlcyliu/">linkedin</a>
</p>

<p>rev. 29.xi.2026</p>
</footer>
```

The Op. lists live on `/writing/` (currently "..." until the first
essay is published): each Op. as a paragraph, then its
entries indented with `style="margin-left:40px"`, one per line:
`No. 1 &nbsp;<a href="/op1/no1/">Title</a>` when published, or
`No. 2 &nbsp;Title (forthcoming)` when not. All visible text there is
placeholder until the owner rewrites it (rule 1).

## Essay page (op<N>/no<N>/index.html)

Laid out like a danluu.com post (owner's request, Nov 2026): a bold title
line with a rule under it, then plain paragraphs of text. Build from
`templates/essay.html`. In order:

1. Link home (owner's name).
2. `<b>Title</b>` then `<hr>`, as danluu.com does. This rule under the
   title is the one exception to hard rule 3.
3. One line: "Op. 1, No. 1." (or "WoO 1.") plus the date, or "Draft."
4. If the owner gives one, his tempo marking (agreed Nov 2026; e.g. in
   French, in Ravel's manner) on its own line, in italics. Never choose one
   for him.
5. For Op. 1 entries only, a borderless two-column table of deal facts:
   Firm, Company, Round and year, Check (the owner dropped ownership,
   fund size, outcome and fund returned, Nov 2026: not reliably
   public). No borders, no header row. Leave a value as "..."
   until the owner supplies it with a source. Never fill in figures yourself.
6. The body: plain `<p>` paragraphs with inline links. Lists as `<ol>` or
   `<ul>`, quotations as `<blockquote>`. A chart or figure only if the owner
   supplies it, as `<img>` with alt text, saved next to the page; never
   decoration.
7. Section headings, only where the owner wrote them: `<p id="sN"><b>...</b></p>`,
   bold at body size, numbered only if he numbered them (Andrew Wu's
   "1.", "2. a." style is fine if that is how he wrote them). If an essay
   has headings and he wants it, a contents list of them goes above the
   body, outside the essay markers.
8. Footnotes as superscript numbers in the text,
   `<sup><a href="#fnN" id="rfN">N</a></sup>`, pointing to an `<ol>` of
   notes at the bottom (`<li id="fnN">`), each ending with
   `<a href="#rfN">[return]</a>` as on danluu.com. Every figure in the deal
   table gets a note with its source.
9. A last line with the previous and next entries, as on danluu.com:
   `← <a>previous</a>` and `<a>next</a> →`, or a link to `/writing/` and
   "(forthcoming)" where there is none yet.

References the owner likes for essay layout: danluu.com/bug-blind/ and
andrewwu.substack.com/p/openai-and-navier-stokes.

## Piano page (/piano/)

- Very little text. The owner said performance should carry this page, not
  writing. Under the title, one line in his words: "Professional solo and
  chamber pianist."
- Two plain lines, each followed by an indented list (`margin-left:40px`),
  one item per line, in the owner's format "Composer: Work, catalogue
  number" (surname only, e.g. "Rachmaninoff: Piano Concerto No. 3 in D minor,
  op. 30"): "Performances" and "Currently
  learning".
- Each performance is the owner's line (composer: work), linked to the video
  on YouTube or Vimeo, opening in a new tab (`target="_blank"
  rel="noopener"`). No embedded players or thumbnails: the owner does not
  want them. Never put video files in the repository.

There is no projects page: the owner removed it (Nov 2026).

## Hosting and domain

- Host on GitHub Pages from the `/docs` folder of the `main` branch of a
  public repository.
- Domain: `dnliu.com`, registered at Porkbun. Verified on GitHub. DNS
  records and `docs/CNAME` are in place. HTTPS is enforced (owner
  confirmed, Nov 2026).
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

## Where things stand (update this as work finishes)

- Homepage first line: the owner wants to add that he was born in Argentina
  and lived there until five. For this line only, he asked Claude to suggest
  wordings (an exception to rule 1); he has not picked one yet. Use his
  chosen wording exactly.
- `/writing/` is "..." until he sends content.
- `/reading/` and `/commonplace/` are "...". Their entry formats are not
  decided yet; ask him before choosing one.

## Open decisions (discussed, not agreed: ask first)

- **Debussy-style end titles.** Each essay closes with a second title in
  parentheses after an ellipsis, as in the Préludes.
- **Dedications.** An essay opens with "to [name]".
- **Incipits.** The homepage list shows each essay's date, title and first
  sentence.
- **A recording on the homepage** instead of only a link to the piano page.
- **Fixed size for Op. 1**, for example six entries, so the opus is a closed
  set.
- **A "things I believe" list, an annual letter, a /now page.**

## Decided against

- Tags, categories, archives by date, or anything that implies volume.
- Music notation or other images as decoration.
- A prominent "no AI" badge or preface.

## Before launch

- No placeholder text or `TODO(owner)` comment remains.
- Every figure in an essay table has a source note.
- The site loads at the custom domain over HTTPS, with and without `www`.
- Pages read correctly on a phone.
## Reading page (/reading/)

What the owner is reading, one item per line, in his words. Format not
decided yet: ask before choosing one.

## Commonplace page (/commonplace/)

Whatever the owner is thinking about, in his own words (rule 1). Short,
informal, unnumbered; formal essays go on /writing/. If he includes a
passage from someone else, it goes in a `<blockquote>` exactly as he gives
it, with the source as he gives it.
