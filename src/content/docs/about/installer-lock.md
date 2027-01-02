---
title: Installer lock and restore points
description: A PIN that keeps a good setup from being changed by mistake, and the copies of the settings the app keeps so a change can be put back.
sidebar:
  order: 5
---

Two things for a tractor that is set up well and should stay that way: the
**installer lock** hides and refuses the setup pages until a PIN is given, and
**restore points** keep copies of the settings so a change can be undone.
Neither is on the Fork Extras page, and the official app has neither.

## Installer lock

**File / Application Menu › Installer Lock**. Nothing is locked until a PIN is
set.

![The Installer Lock page, open: what it does, the line Open: it locks again 30 min after the last use, at the next start, or with Lock Now, then each part with Locked or Not locked: Steer Wizard, AutoSteer Configuration, Smart WAS and Tune on Line, Roll Correction and Vehicle › Roll, and Reset All Settings, Reset of a profile and putting back a restore point are Locked; Vehicle Configuration, Tool Configuration, New, Rename and Delete of profiles, and the Fork Extras and Bar Buttons pages are Not locked; then Lock Now, Change the PIN and Remove PIN](./img/installer-lock.png)

- **Choose what it locks** with each part's **Locked** or **Not locked**
  (changed only while the lock is open). At first: the **Steer Wizard**;
  **AutoSteer Configuration, Smart WAS and Tune on Line**; **Roll Correction
  and Vehicle › Roll**; and **Reset All Settings, a profile's Reset and putting
  back a restore point**. It can also lock **Vehicle Configuration**, **Tool
  Configuration** (implement, U-turn, machine), **New, Rename and Delete of
  profiles**, and the **Fork Extras and Bar Buttons pages**.
- **Set PIN**: 4 to 8 digits, typed twice.
- Locked, the buttons of those parts are hidden on every screen (the left
  bar's AutoSteer Configuration button too), and the app refuses them:
  "Locked by the installer: ... Unlock it in File › Installer Lock."
- **Unlock** with the PIN. It locks again 30 minutes after the last use of a
  part it holds, at every start, or with **Lock Now**. **Change PIN** and
  **Remove PIN** are there while it is open.
- After 5 wrong PINs in a row, each next try waits 60 s.
- **Never locked**: driving, loading a profile, the sections, the lines, and
  the AutoSteer settings that only change how the guidance is shown (the light
  bar, the guidance bar, the nudge step, the XTE display filter). A steering
  test or Free Drive already running can always be stopped.
- The PIN is not kept: only a hash of it, in `InstallerLock.json` in the data
  folder, and never in the log.
- It keeps a good setup from being changed by mistake. It is not a lock
  against someone who means harm.
- A bug report says whether a PIN is set and what it locks.

The idea is from Derek, an installer ([credits](/about/credits/#ideas)): too many people press the
Steer Wizard on a system that was set up well, and reset everything.

## Restore points

**File / Application Menu › Restore Settings**.

![The Restore Settings page: what it does, The installer's setup: Not saved yet, saved by the installer with the installer lock open; Restore points: Made by hand, Dec 19, 08:28 PM, Default / Default, opened, with Putting it back changes: AutoSteer Default, XteFilterMinCm now 2.5, put back 1.5, and XteFilterSeconds now 3, put back 2, and the buttons Put Back and Delete; then Daily, Dec 19, 08:26 PM; Make a Restore Point; and The newest 30 kept by the app and 20 made by hand are kept](./img/restore-settings.png)

- A restore point is a copy of the settings, every vehicle profile with its
  AutoSteer settings, every tool profile and the NTRIP profiles. The fields and
  the jobs are not in it.
- **The app makes one** every day, before the Steer Wizard opens, before
  Reset All Settings or a profile's Reset, and before another point is put
  back. One the same as the newest is not made again. **Make a Restore Point**
  makes one by hand.
- The newest 30 made by the app and 20 made by hand are kept. The newest 10
  are listed; **Show All** lists the rest.
- **Tap a point** to see what putting it back changes, setting by setting,
  with **Put Back** and **Delete** under it. Only a point made by hand can be
  deleted: the app's own go by themselves.
- **Put Back** first keeps the settings in use as a point (**Before settings
  were put back**), so it can be undone. Every file is checked before: a copy
  changed outside the app is not put back. The settings and profiles are then
  read again. Not while AutoSteer is on or the Steer Wizard is open. A profile
  made since is left as it is.
- **The installer's setup**: a copy the installer saves with the installer
  lock open (**Save the Installer's Setup**, later **Replace**). Anyone can
  put it back, locked or not. Only the installer can replace or delete it, and
  the app never removes it.
- The Steer Wizard, opened on a steering already set up, asks first and says a
  restore point is kept, and so does Reset All Settings.
- **After a power cut**, the app may say **Settings Recovered**: it read the copy of the save
  before. Check the AutoSteer settings before you drive, and put a restore point back if they
  are not right.
- While the installer lock holds the resets, **Put Back** and **Delete** are
  hidden, except Put Back for the installer's setup.

_In the simulator: a point made by hand, then the XTE display filter's two
values changed. Putting the point back would set them back._
