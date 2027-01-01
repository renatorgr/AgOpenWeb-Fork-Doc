#!/usr/bin/env python3
"""Checks before publishing the site. Run after `npx astro build`.

    python3 scripts/check_site.py [--private-words FILE]

1. Every link inside the site leads to a page, and every #section to a heading.
2. With --private-words: none of the words in FILE (one per line, kept OUTSIDE
   this public repository) is in the pages, their pictures' text or the
   drawings. The pages never name the fork maintainer, farms, fields or the
   mower conditioner's maker.
3. Every library in package.json has its row in about/credits.md and its
   licence in public/third-party-notices.txt (scripts/notices.py).
Exits 1 when something is wrong.
"""
import argparse
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
BASE = '/AgOpenWeb-Fork-Doc'


def page_of(path):
    p = DIST / path.lstrip('/')
    for c in (p / 'index.html', p, pathlib.Path(str(p) + '.html')):
        if c.is_file():
            return c
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--private-words')
    a = ap.parse_args()
    bad = []
    if not DIST.is_dir():
        sys.exit('build the site first (npx astro build)')
    for f in DIST.rglob('*.html'):
        html = f.read_text(errors='replace')
        for href in re.findall(r'href="(' + BASE + r'/[^"?]*)"', html):
            path, _, anchor = href[len(BASE):].partition('#')
            target = page_of(path) if path not in ('', '/') else page_of('/')
            if target is None:
                bad.append(f'{f.relative_to(DIST)}: no page for {href}')
            elif anchor and f'id="{anchor}"' not in target.read_text(errors='replace'):
                bad.append(f'{f.relative_to(DIST)}: no section #{anchor} in {path}')
    if a.private_words:
        words = [w.strip() for w in open(a.private_words) if w.strip() and not w.startswith('#')]
        for f in list((ROOT / 'src').rglob('*')) + list((ROOT / 'public').rglob('*.svg')):
            if f.suffix not in ('.md', '.mdx', '.astro', '.ts', '.svg', '.mjs', '.css'):
                continue
            text = f.read_text(errors='replace').lower()
            for w in words:
                if re.search(r'(?<![a-z0-9])' + re.escape(w.lower()) + r'(?![a-z0-9])', text):
                    bad.append(f'{f.relative_to(ROOT)}: a private word ("{w[:2]}...")')
    pkg = json.loads((ROOT / 'package.json').read_text())
    credits = (ROOT / 'src/content/docs/about/credits.md').read_text()
    notices = (ROOT / 'public/third-party-notices.txt').read_text()
    for name in [*pkg['dependencies'], *pkg['devDependencies']]:
        if f'`{name}`' not in credits:
            bad.append(f'about/credits.md: no row for {name}')
        if f'npm: {name} (' not in notices:
            bad.append(f'third-party-notices.txt: no licence of {name} (scripts/notices.py)')
    for b in sorted(set(bad)):
        print('BAD', b)
    print('site check:', 'OK' if not bad else f'{len(set(bad))} problem(s)')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
