---
title: The steer module's page
description: The web page of the v4.5_AiO_WEB steer module, tab by tab, with pictures, what the module finds by itself, and what is left to choose.
sidebar:
  order: 3
---

The steer module has its own web page. Open it in a browser on the tractor's
network: `http://aio.local/` or `http://192.168.5.126/`.

**Try it without a board:** the
[simulator](https://renatorgr.github.io/Boards/teensy/) is this same page with
a pretend module behind it. The pictures here come from it. Its bar at the top
chooses the receiver, the IMU and the motor; the real page has no such bar.

:::tip[The ? button]
A **?** in a green ring opens the explanation of what is beside it. Tap it
again to close it.
:::

## What it finds by itself

Nothing has to be set up on this page before the first drive. The module
finds:

| It finds                                     | How                                  |
| -------------------------------------------- | ------------------------------------ |
| The GPS receiver, its speed and its firmware | asks it at start-up                  |
| One antenna or two                           | the receiver sends a heading, or not |
| The IMU: TM171, BNO085 or LSM6DSK320X        | listens at start-up                  |
| Which way the IMU turns                      | the first turns, against the GPS     |
| AgOpenWeb or AgOpenGPS                       | their hello, every second            |
| A XIAO or a second F9P on the GPS2 port      | listens to the port                  |
| A Keya motor, a wheel IMU node               | the first message on the CAN bus     |

What it cannot know is set in the app, not here: the motor's driver and
direction, the WAS's zero and counts per degree, the switch, the wheelbase
and the antennas' position. AgOpenWeb's steer wizard goes through them.

## Status

![The Status tab in its light theme: cards for GNSS, Steering, Dual-antenna heading, IMU, Connections, RTCM corrections and the XIAO, each with its values, green where all is well](./img/fw-tab-status.png)

Everything at a glance. A red or orange box at the top says what is wrong and
what to look at; no box means nothing is. The first card to read when
AutoSteer does not come on is **Steering**: **Last turned off** has the
reason.

## Messages

What the module noticed since it started, only when something changes: a
receiver found, corrections arriving, AutoSteer off and why. The last 60 are
kept.

## Settings

![The Settings tab: the Steering card with Wheel angle from, Check the WAS sensor, Minimum and Maximum speed, Soft start, Kickout delay and Steering loop; This module with Module role, Board LEDs and Watchdog; a closed line Found by itself: AgOpenWeb, UM982, TM171, XIAO; Save and Restore defaults; and the notes about this installation](./img/fw-tab-settings.png)

- **Steering**: where the [wheel angle comes from](/modules/wheel-angle/), the
  WAS check, the speed limits, a soft start, the kickout delay, and the
  steering loop (40 or 100 Hz).
- **This module**: on the tractor or on an
  [implement](/modules/steer-module/#implement-role-a-gps-on-an-implement),
  what the three LEDs mean, and the watchdog.
- **Found by itself**: one line with what the module found. Open it only to
  correct something it got wrong.
- **Notes about this installation**: your own words, kept in the module
  through firmware updates.

![The same tab with two things open: the explanation of Wheel angle from, under its green question mark, and Found by itself, with the operating mode, the dual-antenna heading, the IMU and the GPS2 port](./img/fw-settings-open.png)

**Save** applies everything at once, without a restart (the module role and
the watchdog wait for one). **Restore defaults** goes back to the factory
choices.

## GPS

![The GPS tab with a UM982: the receiver and its firmware, the receiver check with What the Teensy needs all good and AgOpenGPS settings 26 of 26, then position, dual-antenna heading and constellations with Read from the receiver and Write to the receiver, and a command box](./img/fw-tab-gps.png)

- **Receiver check** compares the receiver with what the module needs. When
  something is missing, a button loads the AgOpenGPS settings.
- The cards below read and change the receiver's own settings, for those who
  need it.
- A u-blox receiver can also get
  [new firmware](/modules/steer-module/#new-receiver-firmware-over-the-network)
  here.

## IMU

![The IMU tab with a TM171: its type and status, the calibration card with quality 4 of 5, Calibrate gyro and New install calibration, and its setup](./img/fw-tab-imu.png)

The TM171's calibration and settings. Park the tractor and switch AutoSteer
off first: the buttons are greyed out otherwise.

## Machine

![The Machine tab: the module at 192.168.5.123 sending, and its 19 sections as green squares, all open](./img/fw-tab-machine.png)

What the sprayer or seed drill module reports, as the steer module hears it.
Only to look at.

## CAN

![The CAN tab with a pretend Claas: CAN bus traffic, 120 frames a second, a Keya motor heard; Steer-ready tractors, Heard: Claas steering controller; and the CAN monitor's table with each identifier, its name, rate and last bytes](./img/fw-tab-can.png)

Listens to the CAN bus: a Keya motor, a wheel IMU node, and the steering
controller of a tractor sold ready for autosteer. Such a tractor is only named:
the firmware does not steer it yet.

## Firmware

![The Firmware tab: the installed version and the one on GitHub, Install from GitHub and Install from a file, Go back to the previous firmware, the Teensy's own card with Restart Teensy, and Download the report](./img/fw-tab-firmware.png)

- **Install from GitHub** gets the newest version; **Go back** returns to the
  one before. AutoSteer off and the tractor stopped.
- **Download the report** puts everything in one file, to send when something
  goes wrong.

## Do you need a wizard?

No: there is nothing to go through before the first drive, and a wizard would
only show what the module already found. It says what is wrong instead, on this
page and on the app's screen:

| On the app's screen                                       | What to look at                                                                           |
| --------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `TM171 not set up: module page, IMU tab, Fix TM171 setup` | the button **Fix TM171 setup** on the **IMU** tab                                         |
| `GPS receiver on the GPS2 port: move it to GPS`           | the receiver's plug, on the board                                                         |
| `wrong way: check Invert WAS, Motor direction`            | those two, in the app's steer settings                                                    |
| `wheels did not move: WAS plug, motor driver?`            | the driver in the app's steer settings (Cytron, IBT2 or Danfoss), its power, the WAS plug |
| `current sensor at 100 % at rest: is one fitted?`         | untick **Current Turn** in the app when there is none                                     |
