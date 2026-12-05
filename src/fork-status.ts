// The fork's latest beta build, as its release on GitHub names it:
// https://github.com/renatorgr/AgOpenWeb/releases/tag/beta
//
// When a new beta is built, change it here and take the "Next beta" marks off
// what that beta now has (search the pages for ":::note[Next beta]" and
// "_Next beta._").
export const latestBeta = {
  date: new Date('2026-12-03T16:17:00Z'),
  commit: '0d0b458b',
};

/** A date as "3 December 2026". */
export const longDate = (d: Date) =>
  d.toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    timeZone: 'UTC',
  });
