#!/usr/bin/env python3
"""List the pages' "Next beta" marks, and take off those a beta now has.

A mark is what the latest beta does not have yet. Each one names the fork PRs
it is about in a comment:

    :::note[Next beta]
    <!-- next-beta #480 #481 -->
    Not in the beta of 3 December 2026: it comes with the next one.
    :::

    ... drawn on the tractor (_Next beta._)<!-- next-beta #539 -->, where ...

A mark is in a beta when every PR it names was merged (into the fork's
implements-extras) before the beta's commit.

    python3 scripts/next_beta.py --fork ../agopenweb --beta 0d0b458b          # list
    python3 scripts/next_beta.py --fork ../agopenweb --beta <new> --apply     # take off

--fork is a clone of renatorgr/AgOpenWeb with origin/implements-extras fetched
deep enough to reach the PRs (git fetch --depth=600 origin implements-extras).
Run prettier after --apply.
"""
import argparse
import pathlib
import re
import subprocess
import sys

DOCS = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'content' / 'docs'
TAG = re.compile(r'<!-- next-beta ((?:#\d+\s*)+)-->')
ASIDE = re.compile(r':::note\[Next beta\]\n<!-- next-beta ((?:#\d+\s*)+)-->\n.*?\n:::\n\n?', re.S)
INLINE = re.compile(r'\s*\(_Next beta\._\)<!-- next-beta ((?:#\d+\s*)+)-->')


def git(fork, *args):
    return subprocess.run(['git', '-C', fork, *args], capture_output=True, text=True)


def merge_commit(fork, branch, pr):
    out = git(fork, 'log', '--first-parent', '--format=%H', '--grep', f'^Merge pull request #{pr} from', branch).stdout.split()
    return out[0] if out else None


def in_beta(fork, branch, beta, prs, cache):
    for pr in prs:
        if pr not in cache:
            m = merge_commit(fork, branch, pr)
            cache[pr] = None if m is None else git(fork, 'merge-base', '--is-ancestor', m, beta).returncode == 0
        if cache[pr] is not True:
            return cache[pr]  # False (not in it) or None (PR not found)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fork', required=True)
    ap.add_argument('--beta', required=True, help='the beta release commit')
    ap.add_argument('--branch', default='origin/implements-extras')
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args()
    if git(a.fork, 'cat-file', '-t', a.beta).stdout.strip() != 'commit':
        sys.exit(f'beta commit {a.beta} not in {a.fork}: fetch it first')
    cache, left, gone, unknown = {}, 0, 0, 0
    for f in sorted(DOCS.rglob('*.md')):
        text = f.read_text()
        if 'next-beta' not in text:
            continue
        rel = f.relative_to(DOCS)

        def judge(m):
            nonlocal left, gone, unknown
            prs = re.findall(r'\d+', m.group(1))
            ok = in_beta(a.fork, a.branch, a.beta, prs, cache)
            line = text.count('\n', 0, m.start()) + 1
            state = 'IN BETA' if ok else ('PR NOT FOUND' if ok is None else 'next beta')
            print(f'{state:12} {rel}:{line}  #' + ' #'.join(prs))
            if ok:
                gone += 1
                return '' if m.re is ASIDE else ''
            if ok is None:
                unknown += 1
            left += 1
            return m.group(0)

        new = ASIDE.sub(judge, text)
        text = new
        new = INLINE.sub(judge, text)
        stray = [m.group(0) for m in TAG.finditer(new)]
        if len(stray) > new.count('(_Next beta._)<!--') + new.count(':::note[Next beta]\n<!--'):
            print(f'WARNING {rel}: a next-beta comment not in a known mark shape', file=sys.stderr)
        if a.apply and new != f.read_text():
            f.write_text(new)
    print(f'{gone} in the beta' + (' (taken off)' if a.apply else '') + f', {left} still next beta, {unknown} PR not found')
    if '(_Next beta._)' in ''.join(p.read_text() for p in DOCS.rglob('*.md')) and not a.apply:
        pass


if __name__ == '__main__':
    main()
