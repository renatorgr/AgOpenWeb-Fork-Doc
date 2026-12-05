---
title: Bug reports
description: A bug report about this fork goes to this fork, not to the official maintainers. Screenshots, smaller reports, and what the log adds.
sidebar:
  order: 3
---

The official app's **Send Report** goes to the **official** maintainers, as an
issue on AgOpenGPS-Official/AgOpenWeb. A problem with one of this fork's
changes is not theirs to fix, and they would get it about code they don't
have.

:::caution[Report this fork's problems to this fork]
Don't send a report from this fork to the official maintainers unless you have
checked that the same problem happens in the official app.
:::

## Who it goes to

After **Create Bug Report**, the panel asks who the report is for:

:::note[Next beta]
<!-- next-beta #510 -->

Sending to this fork's GitHub is not in the beta of 3 December 2026. In that
beta, **Save the Report** saves the zip on the device, and a second button
opens a Telegram chat with this fork's maintainer, to send the zip in.
:::

![The whole Bug Report Dump panel after Create Bug Report: an example title and description, Send the report to with this version chosen, an example GitHub username, Take Screenshot, Add Screenshot or File, Send Report, and Save the Report](./img/bug-report-send.png)

_In the app the first choice carries the fork maintainer's name; the picture
shows the GitHub login instead._

- **This version** (the first choice, chosen at first): **Send Report** sends
  the report to this fork's maintainer.
  - It becomes an issue on this fork's GitHub,
    [renatorgr/AgOpenWeb](https://github.com/renatorgr/AgOpenWeb/issues).
  - The zip is kept in a private place that only the maintainer can open. The
    issue is public: it shows the title, the description, the app's version
    and system, and the GitHub username if you give one. The zip never goes on
    it, only a link that opens for the maintainer.
  - A title and description help, but are not needed: on a tractor there is
    often no time to type.
  - A **GitHub username** or an **email** is needed, so the maintainer can
    reply. An email goes only into the zip, never into the public issue.
  - With no internet, the report waits in the app and is sent by itself when
    the device is back online.
  - A build of your own (with local changes, or not published on GitHub) can't
    be sent. **Save the Report** writes the title and description into the zip
    and opens it in the browser, to be saved on the device and sent another
    way.
- **Official maintainers**: the panel says they are the official project, not
  this fork's maintainer, then works as in the official app (it asks for a
  longer title and description).

Screenshots and files added in the panel go into the zip either way.

## What this fork adds to a report

- **Take Screenshot** adds a picture of the whole screen, as it is at that
  moment, without the Bug Report panel over it.
- **The field's background photo is left out** unless **Include the field's
  background image** is ticked. It can be 10 MB or more, and is rarely what a
  bug is about.
- **What you were told**: every message shown, alarm sound, module message and
  dialog (with the button pressed) is in the log as a `[Screen]` line.
- **The steer wizard's results** as `[Steer wizard]` lines, and every
  calibration value in `calibrations.txt` (see
  [Calibration history](/steering/calibration-history/)).
- **The network links**: the log names the computer's links and their
  addresses at the start and at each change, so a report says which link
  dropped.
- With [Implement GPS](/implements/implement-gps/) on, the last 5 minutes of
  its file (_Next beta._)<!-- next-beta #476 -->.

Fork Extras: **Bug report**. Switched off, the panel works as in the official
app: no Take Screenshot, the background image always in, and Send Report to the
official maintainers.
