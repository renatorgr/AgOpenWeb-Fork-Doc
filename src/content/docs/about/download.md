---
title: Download and install
description: Where the beta build of this fork is, how it is made, and how to install it.
sidebar:
  order: 2
---

## The beta build

Get the [beta build of this fork](https://github.com/renatorgr/AgOpenWeb/releases/tag/beta)
from GitHub.

- It has files for Windows, Linux and Android, but none for a Mac (see
  [On a Mac](#on-a-mac)).
- Its title says when it was built and from which commit.
- It is built by hand, not on a schedule, usually once the changes in it have
  had a clean night of simulated jobs.
- Its page on GitHub lists the changes (pull requests) that came in since the
  beta before it.

:::caution[On Windows, do not use the beta of 29 December 2026]
A field with a headland can now and then open with no lines in it, and closing the field then
deletes them from its file. The beta of 30 December 2026 puts it right: update to it. See
[A field that opens without its lines](/field/field-tools/#a-field-that-opens-without-its-lines).
:::

## Do these pages match your beta?

These pages follow this fork's code, which is often a few days ahead of the
beta. Under each page's title is the date the page was last changed and the
date of the latest beta. What the latest beta does not have yet is marked
**Next beta**. When a new beta is out, those marks go.

:::caution[Links to the official downloads]
The official docs and the app's own README point to the official releases.
Those give you the official build, without this fork's changes.
:::

## Installing

Install it as the official app: follow
[Install](https://docs.agopenweb.org/software/install/) in the official docs
for your system. The same hardware, settings and fields work. Coming from AgOpenGPS, see
[Moving from AgOpenGPS](/about/moving-from-agopengps/): at a first start, the app offers to bring
your files over when it finds AgOpenGPS's folder on that computer
(_Next beta._)<!-- next-beta #907 -->.

### On Linux

There is one file for a computer, `agopenweb-linux-x64.tar.gz`, or `-arm64` for a Raspberry
Pi and the like. Extract it, open a terminal in its folder and choose one:

| You want                                            | Command                       |
| --------------------------------------------------- | ----------------------------- |
| The app in its own window, to try it                | `./run.sh`                    |
| The app in its own window, in the applications menu | `./install.sh`                |
| No window: a service that starts with the computer  | `sudo ./install.sh --service` |

With the service, open the screen in a browser at `http://<the computer's address>:5174`.
To update, do the same with the new file. Your fields and settings stay.

Up to the beta of 29 December 2026, and in the official release 26.8.1, the app in its own
window was a file of its own, `agopenweb-launcher-linux-…`, and `agopenweb-linux-…` was only
the service. The launcher file is gone.

`agopenweb-hat-linux-arm64.tar.gz` is only for a Raspberry Pi with the AOW HAT. The HAT's own
installer puts it there.

### On Android

The fork's Android app is an app of its own, **AgOpenWeb (fork)**, installed
beside the official app, with its own folder
(`Android/data/com.agopenweb.android.fork/files/AgOpenWeb`).

To bring your fields and profiles from the official app:

1. Install the fork's APK, start the fork's app once and close it.
2. Connect the tablet to a computer by USB (**File transfer**).
3. Copy the official app's `AgOpenWeb` folder
   (`Android/data/com.agopenweb.android/files/AgOpenWeb`) over the fork's
   (`Android/data/com.agopenweb.android.fork/files/AgOpenWeb`).

Each new beta installs over the last one and keeps them.

With the beta of 30 December 2026 or before, do not choose a connection in the VT card on an
Android tablet: see [The ISOBUS terminal](/about/fork-extras/#the-isobus-terminal).

A fork app from the beta of 15 December 2026 or earlier took the official
app's place (`com.agopenweb.android`). Uninstalling it deletes its folder with
your fields and profiles, so copy that folder to a computer first, then into
the new app's folder as above.

### Opening by itself when the tablet is switched on

Only in the fork's Android app, and off at first: **File / Application Menu ›
App Settings › Start with the Tablet**. AgOpenWeb then opens a little after
Android's home screen does. If the tablet has a PIN or a pattern, it opens
once you unlock it.

It opens as when you tap its icon: no field open and AutoSteer off.

From Android 10 the tablet must also let the app open its window:

1. Press **Start with the Tablet**. Android's page for this opens by itself.
2. Find **AgOpenWeb (fork)** in the list (from Android 11 it shows every app)
   and allow it to **Display over other apps**. On a Samsung that is called
   **Appear on top**.
3. If that switch is greyed out, open Android's **Settings › Apps ›
   AgOpenWeb (fork) › ⋮ › Allow restricted settings**, then try again. This
   happens from Android 15 when the app was installed from a browser or a file
   manager.
4. Go back to AgOpenWeb. As long as the line under the button says **Not
   working yet**, Android has not allowed it: **Allow in Android…** opens that
   page again.

![App Settings on the Android app: Units, System, and under This Tablet the button Start with the Tablet, on, beside Allow in Android…. In orange below: Not working yet: in Android, allow AgOpenWeb (fork) to display over other apps. Greyed out there? Android Settings, Apps, AgOpenWeb (fork), the three dots, Allow restricted settings, then try again](./img/start-with-tablet.png)

Switching the tablet itself on when the charger gets power is up to the
tablet: not every maker offers it.

Seen working on a Samsung Galaxy Tab S7 FE on 24 December 2026, with the beta
of that day, but it took a while to open. From the beta of 26 December 2026 on,
the app asks Android to be among the first to open. An installer who tried that
beta the same day found that it opens quicker. How much quicker was not measured,
so give it time.

### Closing it, and switching the computer off (Windows)

Only in the app's own window on Windows, not in a browser.

**Closing the window** asks what to do:

- **Exit** saves and closes AgOpenWeb. The computer stays on.
- **Switch Off the Computer** asks once more, then saves, closes and switches
  the computer off. Not with AutoSteer on or the tractor moving: the button
  says what to do first.
- **Cancel** goes back.

If the field, the settings or a vehicle or tool profile could not be saved, the computer stays on and a
box says to open AgOpenWeb again and check the field.

![Three boxes. First, Exit AgOpenWeb?: Guidance stops, and other devices lose the web view, with the buttons Exit (The computer stays on), Switch Off the Computer (AgOpenWeb saves and closes first) and Cancel. Second, Switch off the computer?, with Back and a red Switch Off. Third, The power is gone: 47 s, When the count ends, AgOpenWeb saves the field, closes and switches this computer off, with one large button, Keep It On](./img/closing-box.png)

**When the tractor's power goes**: on a tablet or laptop whose charger goes off
with the ignition, the computer can switch itself off. It is off at first, and
shown only on a computer with a battery: **File / Application Menu › App
Settings › Switch Off When the Power Goes**.

![App Settings, This Computer: the button Switch Off When the Power Goes, on, and under it: When the charger loses its power, AgOpenWeb counts down 60 s on the screen, saves, closes and switches this computer off. Keep It On stops the count. It never starts with AutoSteer on or the tractor moving](./img/switch-off-power-goes.png)

- After 10 s without power, a 60 s count shows on the screen. Then it saves,
  closes and switches off.
- **Keep It On** leaves the computer on until the power has been back once. The
  power coming back, AutoSteer on or the tractor moving stop the count too.
- If the power comes back while it is already saving, AgOpenWeb closes and the computer stays
  on.

:::caution[Switching off: not tried on Windows yet]
Closing AgOpenWeb was tried on Windows on 27 December 2026, and works. Switching the
computer off, from the box or when the power goes, was tried only in a test build on
Linux, with a pretend power cut. The first times, stay by the computer and check that the
field was saved.
:::

An installer's idea. On Android no app can switch the tablet off.

### A power cut while it saves

The field, the job and the AutoSteer settings are each saved whole, and the save before is
kept as a copy. If the power goes in the middle of a save, the app reads that copy the
next time and tells you.

- **"The field's file was damaged: the copy of its save before … is used"**: check the lines
  and the boundary.
- **Settings Recovered**: check the AutoSteer settings before you drive.
- With no copy to read, the field is not opened. What is left of it stays in its folder, with
  its jobs.
- Up to the beta of 30 December 2026 nothing is said: AutoSteer can start with the settings
  the app comes with, and a field can open empty. After a power cut, look at both before you
  drive. A [restore point](/about/installer-lock/#restore-points) brings the settings back.

### On a Mac

There is no fork build to download for a Mac: build it yourself (see
[The branches](#the-branches)). A Mac or an iPad can also show the fork's
screen in its browser, from the computer that runs it: see
[Using a second screen](https://docs.agopenweb.org/software/install/second-screen/).

## Keeping it up to date

When a new beta is out, download it and install it the same way. The beta
release on GitHub always holds the newest one. Your fields, jobs, profiles and
settings are kept apart from the program, so they stay.

### Check for Updates

**File / Application Menu › Help › Check for Updates** asks GitHub about this
fork's beta and answers under the button. It needs internet, and it installs
nothing by itself.

In the betas up to 22 December 2026 this button opens the official app's
releases instead. Do not update one of those from there, you would get the
official app: take the new one from
[this fork's beta page](https://github.com/renatorgr/AgOpenWeb/releases/tag/beta).

AgOpenWeb also asks by itself, 10 seconds after it starts and while it runs,
once every 6 hours. When there is a newer beta:

- a **green dot** shows on the File menu's button, on **Help** and on **Check
  for Updates**, until you have updated;
- **Help** opens with the newer beta already there, with its **Download**.

There is no sound and no message over the map, and with no internet it says
nothing. A build you made yourself with changes of your own does not ask.

![The left bar with a green dot on its first button, the File menu's, and beside it the File / Application Menu open, with a green dot on Help too](./img/newer-beta-dot.png)

| It says                                                                   | What to do                                                                                                |
| ------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| You have the latest beta                                                  | Nothing.                                                                                                  |
| There is a newer beta                                                     | Update, as below.                                                                                         |
| This build is newer than the beta                                         | Nothing: you run a build made after it.                                                                   |
| The latest beta is from (date). This build could not be compared with it. | Look at the date. This is what a build of your own can say, or GitHub answered only half of the question. |
| GitHub did not answer                                                     | Check that this device has internet, then press again.                                                    |

![The Help panel on an Android tablet when there is a newer beta: the buttons Documentation, GitHub Repository, Discussions / Forum and Check for Updates, the last with a green dot, and under them a box with There is a newer beta: 22 Dec 2026, 17:30. Open the downloaded file and tap Update. Your fields and settings stay. In the box the buttons Download and Beta Page. Last, YouTube Tutorials](./img/check-for-updates.png)

_An example: GitHub's answer in these two pictures was made up for them._

How to update:

- **Android**: press **Download**, open the downloaded file and tap **Update**.
- **Windows**: press **Download**, close AgOpenWeb, extract the zip over the
  folder it runs from and start it again. If it runs as a service, stop the
  service first and start it after: in that folder, from an administrator
  command prompt, `install-service.cmd -Action stop`, then
  `install-service.cmd -Action start`.
- **Linux**: press **Beta Page**, take the file for your computer and install it as
  [above](#on-linux).

**Download** shows only on the device AgOpenWeb runs on. On a phone or tablet
that only shows its screen there is nothing to install: update the device it
runs on, then reload the page.

**Help › GitHub Repository** opens this fork's repository too, not the
official one.

## The branches

If you build the app yourself:

| Branch                   | What it holds                                                       |
| ------------------------ | ------------------------------------------------------------------- |
| `implements-extras`      | The default branch: the official `develop` plus this fork's changes |
| `develop`                | An exact copy of the official `develop`                             |
| `sync-implements-extras` | The daily update on its way in                                      |

Until 30 November 2026 `implements-extras` was called `pulverizador`. GitHub
sends old links to the new name.

Building it is as for the official app: see the
[README](https://github.com/renatorgr/AgOpenWeb#readme).
