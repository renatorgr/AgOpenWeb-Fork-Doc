# AgOpenWeb Fork Docs (unofficial)

User documentation for [renatorgr/AgOpenWeb](https://github.com/renatorgr/AgOpenWeb),
an **unofficial fork** of [AgOpenWeb](https://github.com/AgOpenGPS-Official/AgOpenWeb),
and for its module firmware in [renatorgr/Boards](https://github.com/renatorgr/Boards).

Link: https://renatorgr.github.io/AgOpenWeb-Fork-Doc/

This is **not** the official AgOpenWeb documentation. The official docs are at
https://docs.agopenweb.org. These pages cover only what the fork adds or does
differently, and link to the official docs for everything else.

The site's tooling and design come from the official
[AgOpenWeb-Doc](https://github.com/AgOpenGPS-Official/AgOpenWeb-Doc), whose
design comes from the
[AgOpenGPS documentation](https://github.com/AgOpenGPS-Official/AgOpenGPS-Documentation)
(MIT, see `LICENSE`).

## Editing

Every page has an **Edit page** link at the bottom that opens the file on
GitHub.

Pages are Markdown files in [`src/content/docs`](src/content/docs). The folder
structure is the URL structure: `src/content/docs/field/u-turns.md` is served at
`/field/u-turns/`, and a folder's `index.md` is its section page. Images go in
an `img` folder next to the pages and are linked relatively, e.g.
`![Wiring](./img/wiring.png)`.

Front matter at the top of each page:

```yaml
---
title: U-turns
description: Optional summary, shown in search results and section listings
sidebar:
  label: Turns # shorter name for the sidebar (optional)
  order: 3 # position in the sidebar, lower comes first
childList: true # section pages: list the child pages at the bottom
externalLink: https://docs.agopenweb.org # the sidebar links there instead
---
```

Write for the operator: short paragraphs, the app's own button names in bold,
and say when something has only been tried in the simulator. No field or farm
names, and no makers' names for the implements.

If you rename or move a page, add its old URL to
[`redirects.json`](redirects.json) so existing links keep working.

## Building

The site is built with [Astro](https://astro.build/) and
[Starlight](https://starlight.astro.build/). It needs Node.js 22.23.4 or newer.

```sh
npm install
npm run dev     # local preview at http://localhost:4321/AgOpenWeb-Fork-Doc/
npm run build   # production build into dist/
npm run format  # format all files with Prettier
```

A push to `main` builds the site and publishes it on GitHub Pages
(`.github/workflows/ci.yaml`). Settings › Pages › Source must be
**GitHub Actions**.
