// The fork's latest beta build, as its release on GitHub names it:
// https://github.com/renatorgr/AgOpenWeb/releases/tag/beta
//
// When a new beta is built, change it here and take the "Next beta" marks off
// what that beta now has: scripts/next_beta.py (see UPDATING.md).
export const latestBeta = {
  date: new Date('2026-12-05T16:53:00Z'),
  commit: '85c7b3a2',
};

// The fork commit (implements-extras) these pages were last checked against:
// every fork PR merged up to it is in the pages, or was judged not worth a
// line. The next check starts from here.
export const forkChecked = {
  commit: '0a07f89c',
  date: new Date('2026-12-06T06:44:21Z'),
};

/** A date as "3 December 2026". */
export const longDate = (d: Date) =>
  d.toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    timeZone: 'UTC',
  });
