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
- **The field's background photo is left out**, whatever its file is called,
  unless **Include the field's background image** is ticked. It can be 10 MB or
  more, and is rarely what a bug is about.
- **What you were told**: every message shown, alarm sound, module message and
  dialog (with the button pressed) is in the log as a `[Screen]` line. A
  message sent with no screen connected says so, and an answer names its
  dialog.
- **The steer wizard's results** as `[Steer wizard]` lines, and every
  calibration value in `calibrations.txt` (see
  [Calibration history](/steering/calibration-history/)). A push that goes
  the wrong way writes its readings.
- **The network links**: the log names the computer's links and their
  addresses at the start and at each change, so a report says which link
  dropped.
- With [Implement GPS](/implements/implement-gps/) on, the last 5 minutes of
  its file.

Fork Extras: **Bug report**. Switched off, the panel works as in the official
app: no Take Screenshot, the background image always in, and Send Report to the
official maintainers.

## The whole day's logs

A report holds only the last 5 minutes of GPS positions and the last lines of
the log, and a report is not always made within 5 minutes of what went wrong.
So this fork keeps the whole day:

- Every GPS position and every line of the log go to the `DayLogs` folder in
  the data folder, a file a day (`gps_<date>.csv`, `log_<date>.txt`). The GPS
  rows also have `sats`, `hdop` and `rtk_hold_m` at the end.
- A report sent to the fork's maintainer takes everything written since the
  last report sent (with none sent yet, today's), and the implement's GPS file
  too. Send one at the end of each job and it holds the whole job.
- Limits: a report takes at most about 40 MB of them, the newest kept, and
  what does not fit waits for the next report; a day's file stops at 256 MB;
  the folder is kept under 2 GB by deleting whole days, oldest first; nothing
  is written with under 512 MB free on the disk.
- A file attached that would make the report larger than the 50 MB the report
  service takes is refused.
- A report holding them is not sent to the official maintainers: make it
  again to send it there.

Fork Extras: **Whole day's logs kept, and sent with a report** (on at first).
Off, nothing is kept and a report has the last 5 minutes, as in the official
app.
