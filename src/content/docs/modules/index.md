---
title: Modules
description: This fork's own module programs, in renatorgr/Boards - the AiO v4.5 steer module with a web page, a Wi-Fi sprayer module and a 19-section seed drill module.
sidebar:
  order: 1
childList: true
---

The module programs that go with this fork are in
[renatorgr/Boards](https://github.com/renatorgr/Boards). They are not the
official AgOpenGPS firmware either, but they speak the official messages, so
they work with the official AgOpenWeb and with AgOpenGPS too.

For the boards themselves (the AiO, its wiring, the GPS receiver, the motor
or valve), read the
[official hardware pages](https://docs.agopenweb.org/hardware/).

## Try the pages without a board

Each module has its own web page. The
[simulator](https://renatorgr.github.io/Boards/) shows them all with pretend
boards behind them, rebuilt from the code on every change.

## What has been tried where

- **Steer module firmware:** runs on the bench with a UM982, F9P or X20P and a
  TM171 or BNO085, and steers the farm's tractors. A dual F9P, a Keya motor and
  steering with a BNO085 have not been tried on a tractor yet.
- **Sprayer module:** used on the sprayer since 22 Nov 2026.
- **Seed drill module and its relay board:** written and checked in tests and
  in KiCad, not yet run on a real board.

:::caution[Test on the bench first]
This firmware steers a tractor and switches sections. Test every new version
on the bench before you use it in the field. It comes with no warranty.
:::

### Pages in this section
