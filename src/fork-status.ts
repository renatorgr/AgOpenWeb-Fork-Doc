// The fork's latest beta build, as its release on GitHub names it:
// https://github.com/renatorgr/AgOpenWeb/releases/tag/beta
//
// When a new beta is built, change it here and take the "Next beta" marks off
// what that beta now has: scripts/next_beta.py (see UPDATING.md).
export const latestBeta = {
  date: new Date('2026-12-07T16:19:00Z'),
  commit: '4b4be9d6',
};

// The fork commit (implements-extras) these pages were last checked against:
// every fork PR merged up to it is in the pages, or was judged not worth a
// line. The next check starts from here.
export const forkChecked = {
  commit: '4f637d8c',
  date: new Date('2026-12-08T07:10:19Z'),
};

/** A date as "3 December 2026". */
export const longDate = (d: Date) =>
  d.toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    timeZone: 'UTC',
  });
