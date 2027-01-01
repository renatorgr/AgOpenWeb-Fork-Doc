# Keeping the pages up to date

These pages describe the fork [renatorgr/AgOpenWeb](https://github.com/renatorgr/AgOpenWeb)
(branch `implements-extras`), which is usually a few days ahead of its
[beta build](https://github.com/renatorgr/AgOpenWeb/releases/tag/beta). A
scheduled check keeps them in step, twice a day.

## What the pages show

- Under each title: the date the page last changed (from git) and the date of
  the latest beta (`src/fork-status.ts`).
- What the latest beta does not have yet carries a **Next beta** mark, with the
  fork PRs it is about in a comment:

  ```md
  :::note[Next beta]
  <!-- next-beta #480 #481 -->

  Not in the beta of 3 December 2026: it comes with the next one.
  :::

  ... drawn on the tractor (_Next beta._)<!-- next-beta #539 -->, where ...
  ```

## Each check

1. Fetch the fork: `git fetch --depth=600 origin implements-extras`.
2. **New fork PRs**: every PR merged after `forkChecked.commit` in
   `src/fork-status.ts`. A PR that changes what a user sees or does (a feature,
   a fix that changes behaviour, a Fork Extras switch, a setting, a button, a
   message, the README's fork section) gets a line or a section on the right
   page, marked **Next beta** with its PR number. Review fixes, tests, harness
   work and syncs with the official app usually change nothing to tell.
   Then set `forkChecked` to the commit checked.
   **The work of others**: when a PR brings in something of somebody else's (code, a
   library, a picture, a protocol, an idea), credit it in the same run: a row or a
   line in `src/content/docs/about/credits.md`, the same as in the fork's README
   ("Credits and licences") or the README of its program in Boards, and the name
   with its link on the page about it.
3. **New beta**: when the beta release names another commit than
   `latestBeta.commit`, set `latestBeta` to it and take its marks off:
   `python3 scripts/next_beta.py --fork <clone> --beta <commit> --apply`.
4. **Drill GPS results**: when a new day of the seed drill's GPS logs has
   been analysed, add it to `src/content/docs/implements/implement-gps-results.md`
   (a section for the day in words and tables, the day added to the five
   `all-days-*.png` charts, and what changed under "Still open"). Every day is
   measured the same way and shown in the same charts, so the days can be
   compared: no chart of a new kind for one day. Then move the date in its
   `<!-- results-up-to: YYYY-MM-DD -->` comment to that day. Charts only in
   English, with no field or farm names and no coordinates.
5. `npx prettier --write .`, `npx astro build`, then
   `python3 scripts/check_site.py --private-words <file kept outside this repository>`.
6. Commit to `main`; the site deploys by itself.

## Rules for the pages

- English. Every page makes clear this is a fork, not the official app.
- Only what the fork adds or changes; link to
  [docs.agopenweb.org](https://docs.agopenweb.org) for the rest.
- No names of people (the GitHub login only), farms or fields, and no maker or
  model of the mower conditioner. The exception is a credit: the makers of public
  projects, and people who agreed to be named. Anybody else is "an installer".
- A library added to this site gets its row in `about/credits.md` and its licence in
  `public/third-party-notices.txt` (`python3 scripts/notices.py`) in the same commit.
  `check_site.py` fails without them.
