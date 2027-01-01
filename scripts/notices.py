#!/usr/bin/env python3
"""Write public/third-party-notices.txt: the licence of each library the site uses.

    python3 scripts/notices.py      # after npm ci

Run it when a library is added or updated, and give a new one its row in
src/content/docs/about/credits.md too. check_site.py fails without both.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
# In the built pages as well, but not in package.json: Starlight brings it.
ALSO = ['pagefind']


def main():
    pkg = json.loads((ROOT / 'package.json').read_text())
    out = [
        'The work of others in this documentation site, with the licences.',
        'Who made what is on the page "Credits and licences".',
        '',
        'The design: AgOpenGPS documentation and AgOpenWeb-Doc (github.com/AgOpenGPS-Official)',
        '',
        (ROOT / 'LICENSE').read_text().strip(),
    ]
    for name in sorted([*pkg['dependencies'], *pkg['devDependencies'], *ALSO]):
        d = ROOT / 'node_modules' / name
        p = json.loads((d / 'package.json').read_text())
        text = '\n\n'.join(f.read_text().strip() for f in sorted(d.glob('LICENSE*')) if f.is_file())
        text = text or '\n\n'.join(f.read_text().strip() for f in sorted(d.glob('LICENSE/*')))
        if not text:
            raise SystemExit(f'{name}: no licence file')
        out += ['', '=' * 72, f'npm: {name} ({p["license"]})', '=' * 72, '', text]
    (ROOT / 'public' / 'third-party-notices.txt').write_text('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
