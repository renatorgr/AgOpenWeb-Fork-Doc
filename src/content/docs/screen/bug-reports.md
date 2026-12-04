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

- **This version** (the first choice, named after this fork's maintainer):
  1. **Save the Report** writes the title and description you typed into the
     zip, and opens it in the browser to be saved on the device (it may ask
     where).
  2. **Open a Telegram Chat** opens a chat with this fork's maintainer, to send
     the zip in.
- **Official maintainers**: the panel says they are not this fork's
  maintainer, then works as in the official app.

Screenshots and files added in the panel go into the zip either way.

## What this fork adds to a report

![The Bug Report Dump panel with an example title and description, the Include the field's background image box and Create Bug Report](./img/bug-report-panel.png)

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
  its file.

Fork Extras: **Bug report**. Switched off, the panel works as in the official
app: no Take Screenshot, the background image always in, and Send Report to the
official maintainers.
