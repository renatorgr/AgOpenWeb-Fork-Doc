---
title: Fork Extras page
description: Switch this fork's extras off one by one, so that point of the app works the official way.
sidebar:
  order: 3
---

**File / Application Menu › Fork Extras** lists this fork's extras with a
switch for each. An extra switched off works the official way at that point,
so you can try a job without it, on the tractor, without installing another
build.

## How the switches behave

![The whole Fork Extras page, scrolled to the end: each of the fork's extras with an On button, what it does when on, and the official way when off](./img/fork-extras-page.png)

- Every extra is **on** at first, except the diagnostics line, which is off as
  in the official app.
- The choice is kept **on this computer**, not in the vehicle or tool profile.
- Each change is written in the log, and a bug report lists the extras that
  are off.
- The extras that change the steering are switched **only with AutoSteer
  off**. The simulator's time-lapse is switched only with the 10x off. The
  virtual terminal changes the next time AgOpenWeb starts.
- A setting of an extra that is switched off is hidden, not lost: it is there
  again when the extra is switched back on.

:::note[Always on]
The safety stops (a hard fence, a hard obstacle, the end of a pass with no
U-turn, a module heard on two network links), the bug fixes and the log lines
have no switch. With every extra off this is still not the official app: for
that, install the official one.
:::

## The list

In the page's order. "Off" is what the app does with the extra switched off.

| Extra                                             | Off                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Field card beside the buttons                     | The field data card opens under the fix readout, over the map.                                                                                                                                                                                                                                                                                                                                      |
| Field card see-through and compact                | The card is solid, its rows and buttons spaced as before.                                                                                                                                                                                                                                                                                                                                           |
| Rate counts the sections on                       | Rate is the speed times the whole implement, even with the sections off.                                                                                                                                                                                                                                                                                                                            |
| Ground left, time left and work time              | Remaining is the boundary less the area worked; time left is at the speed times the whole implement. No work time.                                                                                                                                                                                                                                                                                  |
| Slow down before a Go around bend                 | No warning; the bend is steered the same.                                                                                                                                                                                                                                                                                                                                                           |
| Slow down before a U-turn                         | No warning; the U-turn is steered the same.                                                                                                                                                                                                                                                                                                                                                         |
| A front implement round bends                     | The tractor steers the pass itself, and a front implement runs outside it round a bend. Only with AutoSteer off.                                                                                                                                                                                                                                                                                    |
| An S onto a line beside a hard fence              | The line is joined as anywhere else: a front implement can swing over the fence. Only with AutoSteer off.                                                                                                                                                                                                                                                                                           |
| Go around, low obstacles and the obstacle tools   | An obstacle chosen as Go around gets a U-turn before it, and a low one is hard. The tools are hidden. Only with AutoSteer off.                                                                                                                                                                                                                                                                      |
| The U-turn tab's extras                           | Turned at the first crossing, the nearest point of a new line, AutoSteer off at a dead end, U-turns planned for the tractor, no teardrop, U-turns at the turn line. Only with AutoSteer off.                                                                                                                                                                                                        |
| Field tools                                       | Move the field, Along the Passes and Unpainted in an area are hidden. A headland made along the passes stays.                                                                                                                                                                                                                                                                                       |
| Steering tests                                    | No Tune the Wheel Response step in the wizard, no Tune on Line, no Bench. Only with AutoSteer off.                                                                                                                                                                                                                                                                                                  |
| Map drawings                                      | Section bars instead of implement pictures, the plain coverage colour, the vehicle pictures as they are, no GPS antennas, the green path of a U-turn and of the way onto a pass drawn for the tractor (_Next beta._)<!-- next-beta #577 -->, a reversible plough's or a mower conditioner's strip painted where the tool settings put it, not where it works (_Next beta._)<!-- next-beta #580 -->. |
| Bug report                                        | No Take Screenshot, the field's background image always in, and Send Report to the official maintainers.                                                                                                                                                                                                                                                                                            |
| U-turn skip kept per field                        | The skip choice is kept until AgOpenWeb closes, and the next field opened gets the last one used.                                                                                                                                                                                                                                                                                                   |
| Headland, U-turn skip and line kept per implement | The field has one headland, one skip choice and one line, whatever the implement.                                                                                                                                                                                                                                                                                                                   |
| SIM button only while the simulator is on         | SIM shows on the map whenever the simulator bar is closed.                                                                                                                                                                                                                                                                                                                                          |
| Tilt and view buttons folded away                 | The tilt, zoom and view mode buttons always show.                                                                                                                                                                                                                                                                                                                                                   |
| Buttons hidden on the Bar Buttons page            | Every button shows on the bars.                                                                                                                                                                                                                                                                                                                                                                     |
| The simulator's 10x is a time-lapse               | 10x drives the simulated tractor ten times faster. Only with the 10x off.                                                                                                                                                                                                                                                                                                                           |
| Speeds in km/h                                    | Speeds read "kph".                                                                                                                                                                                                                                                                                                                                                                                  |
| Diagnostics line (FPS, LINK, CTRL)                | Off by default: shown only with the `.show_dev_overlay` file in the AgOpenWeb folder, as official.                                                                                                                                                                                                                                                                                                  |
| Web cards                                         | No web cards.                                                                                                                                                                                                                                                                                                                                                                                       |
| AgShare                                           | No AgShare.                                                                                                                                                                                                                                                                                                                                                                                         |
| ISOBUS virtual terminal                           | No virtual terminal. Changes at the next start.                                                                                                                                                                                                                                                                                                                                                     |

The last three are built into the official app too, but switched off there
until its version 1.0. This fork runs them.

## Where each extra is explained

- [Field card, see-through card, rate, ground left and work time, km/h, bar
  buttons, camera pad, SIM button, diagnostics line](/screen/screen-extras/)
- [Front implement round bends, S beside a fence, U-turns planned for an
  implement](/implements/front-and-trailed/)
- [Go around, low obstacles and the obstacle tools](/field/obstacles/)
- [The U-turn tab's extras, skip per field, slow down before a
  U-turn](/field/u-turns/)
- [Field tools](/field/field-tools/)
- [Steering tests](/steering/)
- [Map drawings](/implements/pictures/)
- [Bug report](/screen/bug-reports/)
- [Headland, U-turn skip and line kept per implement](/implements/per-implement/)
- [The simulator's 10x](/screen/simulator/)
