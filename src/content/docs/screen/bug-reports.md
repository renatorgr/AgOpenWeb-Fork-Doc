---
title: Bug reports
description: A bug report about this fork goes to this fork, not to the official maintainers. Screenshots, smaller reports, and what the log adds.
sidebar:
  order: 5
---

The official app's **Send Report** goes to the **official** maintainers, as an
issue on AgOpenGPS-Official/AgOpenWeb. Their report service takes reports only
from the official app, and a problem with one of this fork's changes is not
theirs to fix. So in this fork **Send Report** always sends the report to this
fork's maintainer.

:::caution[Report this fork's problems to this fork]
To report a problem to the official maintainers, first check that it happens
in the official app too, and send the report from there.
:::

## Where it goes

After **Create Bug Report**, the panel says the report goes to this fork's
maintainer, and that the official maintainers take reports only from the
official app:

![The whole Bug Report Dump panel after Create Bug Report: an example title and description, the note that this is renatorgr's version and that Send Report sends the report to renatorgr, the note that the official maintainers take reports only from the official AgOpenWeb, an example GitHub username, Take Screenshot, Add Screenshot or File, Send Report, and Save the Report](./img/bug-report-send.png)

_In the app the notes carry the fork maintainer's name; the picture shows the
GitHub login instead._

- **Send Report** makes an issue on this fork's GitHub,
  [renatorgr/AgOpenWeb](https://github.com/renatorgr/AgOpenWeb/issues).
- The zip is kept in a private place that only the maintainer can open. The
  issue is public: it shows the title, the description, the app's version and
  system, and the GitHub username if you give one. The zip never goes on it,
  only a link that opens for the maintainer.
- The version is the app's own, for example 26.8.1.
  Reports from the betas up to that of 26 December 2026 say 1.0.0.0 whatever the app: only
  the commit beside it is right.
- A title and description help, but are not needed: on a tractor there is
  often no time to type.
- A **GitHub username** or an **email** is needed, so the maintainer can
  reply. An email goes only into the zip, never into the public issue.
- When it has gone, the panel says **Sent as issue #…. Thank you!** with the issue's
  number, in a green box with a tick.
- With no internet, the report waits in the app and is sent by itself when the
  device is back online.
- A build of your own (with local changes, or not published on GitHub) can't
  be sent. **Save the Report** writes the title and description into the zip
  and opens it in the browser, to be saved on the device and sent another way.
- Screenshots and files added in the panel go into the zip.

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
- **What an ISOBUS implement and the terminal said** to each other, in
  `isobus/terminal.log`, up to about 10 MB, the newest kept. None of the
  tractor's other messages. The log also says which part of an implement's
  screens the terminal refused, and why. First used with a real sprayer on
  29 December 2026.
- **The link to the CAN adapter or gateway**, as `VT link: …` lines in the log: when it
  connects and when it goes, and why. (_Next beta._)<!-- next-beta #834 -->
- **The boards' own lines**, as `[Board] …` in the log: what the steer module,
  the sprayer or the seed drill module wrote in its own log, and when it started
  again. A board keeps only its last lines, and loses them at a restart. It
  needs the boards' firmware of 25 December 2026 or later, and has not been tried with real
  boards yet.
- **How the map was drawn**, as one `[Perf]` line a minute for each screen: how
  often it was drawn, how long each drawing took, the connection to the screen,
  and how much of the time the tractor was moving and working. With it, a report
  of a slow map can be looked at afterwards.
  (_Next beta._)<!-- next-beta #820 -->

Fork Extras: **Bug report: screenshot and field image**. Switched off: no Take
Screenshot and the background image always in, as in the official app. Send
Report still goes to this fork's maintainer.

## The whole day's logs

A report holds only the last 5 minutes of GPS positions and the last lines of
the log, and a report is not always made within 5 minutes of what went wrong.
So this fork can keep the whole day, once its extra is switched on:

- Every GPS position and every line of the log go to the `DayLogs` folder in
  the data folder, a file a day (`gps_<date>.csv`, `log_<date>.txt`). The GPS
  rows also have `sats`, `hdop`, `rtk_hold_m` and `wheel_angle` at the end: the angle the
  wheels are at, beside `steer_angle`, the one asked for.
- A report sent to the fork's maintainer takes everything written since the
  last report sent (with none sent yet, today's), and the implement's GPS file
  too. Send one at the end of each job and it holds the whole job.
- Limits: a report takes at most about 40 MB of them, the newest kept, and
  what does not fit waits for the next report; a day's file stops at 256 MB;
  the folder is kept under 2 GB by deleting whole days, oldest first; nothing
  is written with under 512 MB free on the disk.
- A file attached that would make the report larger than the 50 MB the report
  service takes is refused.

The days kept can be looked at again in the app: see
[Replay a day](/screen/replay-a-day/).

Fork Extras: **Whole day's logs kept, and sent with a report** (off at first
since 19 December 2026: a whole day of your GPS positions kept on your
computer, and sent with a report, is yours to choose).
Off, nothing is kept and a report has the last 5 minutes, as in the official
app.

## The day's work in a shared folder

**File / Application Menu › Fork Extras**, under the groups, has the box
**Send the Day's Work**. It puts the day's records in a folder of a cloud drive
on the computer (Google Drive for desktop, for example), to look at them on
another computer without a bug report or a copy by hand.

![The box Send the Day's Work: what it sends and never sends, the shared folder, Automatically when a field is closed Off, Send Today's Work Now, and under it a green box with a tick, Sent 20:26, 4 files, 164 kB, and the names of the files](./img/send-the-days-work.png)

_Taken with a pretend Drive folder on a Linux computer. On Windows the folder
is in the drive that Google Drive makes._

1. Make a folder named `Agopenweb` in your Google Drive, and tap **Find Drive
   Folder**. It is the same folder as the
   [hand tests' shared folder](/screen/hand-tests/#a-shared-folder), where
   another one can be chosen by its path.
2. Tap **Send Today's Work Now**, or switch on **Automatically when a field is
   closed** (off at first). Then it sends 10 seconds after a field is closed,
   and when the app starts.

The files go to `Work records` in that folder, each with the day and the
computer's name:

| File                | What it has                                                                   |
| ------------------- | ----------------------------------------------------------------------------- |
| `gps_…zip`          | the day's GPS positions, from the whole day's logs                            |
| `log_…zip`          | the day's log lines, from the whole day's logs                                |
| `ImplementGps_…zip` | the implement's GPS, when it has its own                                      |
| `jobs_…zip`         | the jobs worked that day, with their fields, and the calibrations of that day |
| `day_…txt`          | a list of what each zip has, and of what was left out                         |

- The GPS positions and the log lines are there only with **Whole day's logs
  kept** on (off at first). With it off, the box says so.
- A zip has at most 9 MB; what does not fit goes in a second one, `_2`.
- Each send also looks at the 3 days before, and sends the ones that changed
  since they were last sent. A day sent again takes the place of the first.
- The line under the button says what was done: **Sent** with the time and the
  size, **Nothing new to send**, **Nothing to send for today**, or why it was
  not sent.
- Never sent: the app's settings, the AgShare link, the NTRIP casters, the
  treatment records and the fields' pictures. A field's file over 5 MB is left
  out, and the list says so.

The zips hold your GPS positions and your fields: whoever can open that Drive
folder can see them.

:::caution[Not tried with a real Google Drive yet]
Tried so far with a pretend Drive folder. After the first send, check that the
files show in Google Drive.
:::

The official app has no such box.
