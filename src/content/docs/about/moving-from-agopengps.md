---
title: Moving from AgOpenGPS
description: Bring your tractors, implements, NTRIP caster and fields over from AgOpenGPS inside the app, from its folder or from a .zip of it on an Android tablet.
sidebar:
  order: 3
---

:::note[Next beta]
<!-- next-beta #904 #907 -->

**Import from AgOpenGPS** is not in the beta of 1 January 2027 yet. Until it is, copy the folders
[by hand](#by-hand).

:::

**File / Application Menu › Import from AgOpenGPS** brings over what you have in AgOpenGPS:
vehicles, tools, AgIO's NTRIP caster with its login, and fields. AgOpenGPS can stay installed: its
folder is only read, never changed.

:::caution[Tried only with made-up files]
It was tried on Linux, with AgOpenGPS files made for the test. Not yet on Windows, on a tablet or
with a farmer's own AgOpenGPS folder. Look at each profile and field before you use it.
:::

## Import it

**At a first start it opens by itself, once**, when AgOpenWeb has no field, vehicle or tool of yours
yet and there is an AgOpenGPS folder in `Documents` on the computer it runs on. Nothing comes in
until you press **Import**. Later, open it from the menu:

1. Stop the tractor and switch AutoSteer off. The button is locked while the tractor moves.
2. Open **File / Application Menu › Import from AgOpenGPS**. The app looks for AgOpenGPS's folder
   on the computer it runs on (`Documents/AgOpenGPS`) and lists what is in it. For another folder,
   press **Another Folder…**, type where it is and press **Look There**.
3. Tick what you want. What AgOpenWeb does not have yet is ticked already.
4. Press **Import**. The list after it says what came in, and what did not and why.
5. Choose the vehicle and the tool in **Vehicle & Tool**. The ones in use do not change by
   themselves. Before you steer, check their measures, **the side the antenna is on** and the
   wheel angle sensor.

![The list: Found in /home/farmer/Documents/AgOpenGPS. Tick what to import. Two vehicles, two tools and the NTRIP caster are ticked. Of three fields, Demo field is not ticked, and says Already in AgOpenWeb: ticked, it comes in beside it as Demo field (AOG). At the bottom, Another Folder… and Import (7)](./img/import-from-agopengps-list.png)

_In the simulator, with a made-up AgOpenGPS folder._

**Nothing you have in AgOpenWeb is written over.** A name it already has is not ticked. Ticked, it
comes in beside yours as "name (AOG)".

![The report: Imported: 7, with the names of the two vehicles, the two tools, the caster and the two fields, what to check before you steer, and what is not brought over. At the bottom, Import More, Vehicle & Tool and Fields and Jobs](./img/import-from-agopengps-report.png)

- A field is converted the first time you open it. Its worked area becomes a job of its own.
- The caster becomes the one in use only if NTRIP was on in AgIO and you have no default one here.
  It connects from the next start on.
- Files from before AgOpenGPS 6.8.2, with the vehicle and the tool in one, are listed too. They are
  ticked only when there are no newer ones.
- With the [installer lock](/about/installer-lock/) on profiles, only the fields and the caster
  come in.

### On an Android tablet, or from another computer

1. On the computer with AgOpenGPS, make a `.zip` of its `AgOpenGPS` folder, in `Documents`.
2. Copy the `.zip` to the tablet, or to the computer whose screen you use.
3. In **Import from AgOpenGPS**, press **Choose the .zip…** (under **Another Folder…** when a list
   already shows) and go on as above.

- Put **one** AgOpenGPS folder in the `.zip`. With two, such as a backup beside it, it is refused.
- 128 MB at most. If it is larger, put only the folders `VehicleProfiles`, `ToolProfiles`,
  `Environment`, `AgIO` and `Fields` in it.
- Only the screen in control can send it. Its files are deleted when you close the panel.

## What does not come over

- **Units (metric or imperial)**: set them in **App Settings**. Copied by hand they do not come
  over either, in our test, though the official page says they do.
- The language, colours, hotkeys, sounds and the window's layout.
- Tram lines already drawn, AgIO's network settings and the AgShare key.

**Run only one of the two programs at a time.** Both talk to the modules on the same network ports.

## By hand

Follow [Moving from AgOpenGPS](https://docs.agopenweb.org/software/moving-from-agopengps/) in the
official docs: you copy five folders into AgOpenWeb's data folder with AgOpenWeb closed. It works
the same in this fork. On Android this fork has [a folder of its own](/about/download/#on-android).
