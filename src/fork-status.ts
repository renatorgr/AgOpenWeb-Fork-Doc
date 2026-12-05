// The fork's latest beta build, as its release on GitHub names it:
// https://github.com/renatorgr/AgOpenWeb/releases/tag/beta
//
// When a new beta is built, change it here and take the "Next beta" marks off
// what that beta now has: scripts/next_beta.py (see UPDATING.md).
export const latestBeta = {
  date: new Date('2026-12-03T16:17:00Z'),
  commit: '0d0b458b',
};

// The fork commit (implements-extras) these pages were last checked against:
// every fork PR merged up to it is in the pages, or was judged not worth a
// line. The next check starts from here.
export const forkChecked = {
  commit: '6f45bbe3',
  date: new Date('2026-12-05T11:10:00Z'),
};

/** A date as "3 December 2026". */
export const longDate = (d: Date) =>
  d.toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    timeZone: 'UTC',
  });
