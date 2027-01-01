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

![The Fork Extras page as it opens: eight folded groups, Steering, U-turns, Field, headland and obstacles, Field card, Map and screen, Simulator, Bug reports, logs and diagnostics, and Cards and AgShare, each saying how many of its extras are on: Steering 5 of 6, Map and screen 4 of 5, Bug reports, logs and diagnostics 1 of 3, the others all on; under them the box Send the Day's Work, with no shared folder set, and Always on](./img/fork-extras-groups.png)

- The extras are in 8 groups that fold: tap a group to open it. Each group
  says how many of its extras are on.
- Every extra is **on** at first, except the diagnostics line, which is off
  as in the official app, the XTE display filter, the colours on the Steer
  Response slider and the whole day's logs. The U-turn planner is on at first
  too, as in the official app.
- The choice is kept **on this computer**, not in the vehicle or tool profile.
- Each change is written in the log, and a bug report lists the extras that
  are off.
- The extras that change the steering are switched **only with AutoSteer
  off**. The simulator's time-lapse is switched only with the 10x off. The
  virtual terminal and the U-turn planner change the next time AgOpenWeb
  starts.
- A setting of an extra that is switched off is hidden, not lost: it is there
  again when the extra is switched back on.
- Under the groups, the box **Send the Day's Work** is not an extra: see
  [The day's work in a shared folder](/screen/bug-reports/#the-days-work-in-a-shared-folder).

:::note[Always on]
The safety stops (a hard fence, a hard obstacle, the end of a pass with no
U-turn, a module heard on two network links), the bug fixes and the log lines
have no switch. With every extra off this is still not the official app: for
that, install the official one.
:::

## The list

In the page's groups and order. "Off" is what the app does with the extra
switched off.

![The whole Fork Extras page with every group opened: each extra with its On or Off button, what it does when on, and the official way when off. Off: the colours on the Steer Response slider, the XTE display filter, the whole day's logs and the diagnostics line; the U-turn planner, named U-turns by the search planner, is on. The box Send the Day's Work is under the groups](./img/fork-extras-page.png)

### Steering

| Extra                                                | Off                                                                                                                                                                                  |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A front implement round bends                        | The tractor steers the pass itself, and a front implement runs outside it round a bend. Only with AutoSteer off.                                                                     |
| An S onto a line beside a hard fence                 | The line is joined as anywhere else: a front implement can swing over the fence. Only with AutoSteer off.                                                                            |
| Steering tests                                       | No Tune the Wheel Response step in the wizard, no Tune on Line, no Bench, no Wheel. Only with AutoSteer off.                                                                         |
| Each implement's own steer angle in work             | One WAS zero for every implement, nothing added in work, and Smart WAS takes every reading for the WAS zero. The setting is hidden and kept. Only with AutoSteer off.                |
| Forwards or reverse known at the start (one antenna) | With one antenna, the first movement after a start is taken as forwards: backed out first, the tractor is drawn the wrong way round until it is tapped on the map (Reset Direction). |
| Colours on the Steer Response slider                 | Off at first: the slider and its number only, as official.                                                                                                                           |

### U-turns

| Extra                         | Off                                                                                                                                                                                                                                                                         |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The U-turn tab's extras       | Turned at the first crossing, the nearest point of a new line, AutoSteer off at a dead end, U-turns planned for the tractor, no teardrop, U-turns at the turn line. Only with AutoSteer off. All but joining a new line act only with the U-turn method before the planner. |
| Slow down before a U-turn     | No warning; the U-turn is steered the same.                                                                                                                                                                                                                                 |
| U-turn skip kept per field    | The skip choice is kept until AgOpenWeb closes, and the next field opened gets the last one used.                                                                                                                                                                           |
| U-turns by the search planner | The U-turn method before the planner makes them, with its turn style, Smoothing and the U-turn tab's extras. Changes at the next start.                                                                                                                                     |

### Field, headland and obstacles

| Extra                                             | Off                                                                                                                            |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Go around, low obstacles and the obstacle tools   | An obstacle chosen as Go around gets a U-turn before it, and a low one is hard. The tools are hidden. Only with AutoSteer off. |
| Slow down before a Go around bend                 | No warning; the bend is steered the same.                                                                                      |
| Field tools                                       | Move the field, Along the Passes and Unpainted in an area are hidden. A headland made along the passes stays.                  |
| Headland, U-turn skip and line kept per implement | The field has one headland, one skip choice and one line, whatever the implement.                                              |
| A zone for each line                              | Every line's passes are shown everywhere, as in the official app. A zone already set is kept.                                  |

### Field card

| Extra                                | Off                                                                                                                                   |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| Field card beside the buttons        | The field data card opens under the fix readout, over the map.                                                                        |
| Field card see-through and compact   | The card is solid, its rows and buttons spaced as before.                                                                             |
| Rate counts the sections on          | Rate is the speed at that moment times the whole implement, even with the sections off.                                               |
| Ground left, time left and work time | Remaining is the boundary less the area worked; time left is at the speed times the whole implement. No work time and no Session row. |

### Map and screen

| Extra                                  | Off                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Map drawings                           | Section bars instead of implement pictures, the plain coverage colour, the vehicle pictures as they are, the GPS antenna as a plain dot (none up to the beta of 29 December 2026), the green path of a U-turn and of the way onto a pass drawn for the tractor, a reversible plough's or a mower conditioner's strip painted where the tool settings put it, not where it works, the app's own pictures in place of imported drawings, whose rows are hidden, and no list of implements for a new tool. |
| Tilt and view buttons folded away      | The tilt, zoom and view mode buttons always show.                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Buttons hidden on the Bar Buttons page | Every button shows on the bars, and no quick buttons.                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Speeds in km/h                         | Speeds read "kph".                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| XTE display filter                     | Off at first: the light bar shows the real distance from the line.                                                                                                                                                                                                                                                                                                                                                                                                                                      |

### Simulator

| Extra                                     | Off                                                                       |
| ----------------------------------------- | ------------------------------------------------------------------------- |
| The simulator's 10x is a time-lapse       | 10x drives the simulated tractor ten times faster. Only with the 10x off. |
| SIM button only while the simulator is on | SIM shows on the map whenever the simulator bar is closed.                |

### Bug reports, logs and diagnostics

| Extra                                         | Off                                                                                                                                         |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| Bug report: screenshot and field image        | No Take Screenshot, and the field's background image always in. Send Report still goes to this fork's maintainer.                           |
| Whole day's logs kept, and sent with a report | Off at first (since 19 December 2026): nothing is kept, and a report has the last 5 minutes of GPS positions and the last lines of the log. |
| Diagnostics line (FPS, LINK, CTRL)            | Off by default: shown only with the `.show_dev_overlay` file in the AgOpenWeb folder, as official.                                          |

### Cards and AgShare (off in the official app)

| Extra                   | Off                                             |
| ----------------------- | ----------------------------------------------- |
| Web cards               | No web cards.                                   |
| ISOBUS virtual terminal | No virtual terminal. Changes at the next start. |
| AgShare                 | No AgShare.                                     |

The three in the last group are built into the official app too, but switched
off there until its version 1.0. This fork runs them.

## The ISOBUS terminal

The **VT** button on the left opens a card with an ISOBUS implement's own screens, as on
the tractor's terminal, and its buttons can be pressed there. It does no section control.

:::caution[Only for trying it, parked]
What a sprayer does when the tablet or the CAN adapter stops in the middle of the work has
not been tried. Keep the implement's own terminal for the work.
:::

:::note[Next beta]
<!-- next-beta #865 #866 #868 #890 -->

Not in the beta of 30 December 2026 yet:

- **A real sprayer's screens show.** The terminal now says its language and units, which
  that sprayer waits for, and takes screens where one object replaces another of a different
  kind. With a test build that had both, the sprayer's work page, settings and jobs showed
  on 31 December 2026, and its buttons worked. In the beta of 30 December its screens load
  to the end and do not show.
- **Screens with an animation or an external object** are taken. Those with a colour palette
  or a maker's own kind of object are still refused.
- **An ACK key closes an implement's alarm.** Most alarms have no key of their own, and until
  now the only way out of one was to disconnect. While an alarm is on the screen, the card
  shows a red **ACK** key at the bottom of the soft keys, for the screen in control. Tried
  with a real sprayer's recorded screens on a computer, not on the sprayer yet.
- **CANlink on the network**, below.
- **On an Android tablet**, choosing a CAN adapter or a gateway closes the whole app in the
  beta of 30 December, and it closes again each time it is opened. With that beta, leave the
  VT card's connection alone on Android.

:::

The card's gear says how the terminal reaches the implement's CAN bus:

- **CAN adapter on this device**: an slcan USB adapter, such as a CANable.
- **Gateway on the network**: a box on the machine's network that speaks AgOpenWeb's own link.
- **CANlink on the network**: a CAN connection that several programs share, so the terminal
  and AOG-TaskController can use the same one. It is a Proemion CANlink, the program
  `can-tcp-hub` on a computer, or a Teensy that serves its ISO-Bus. Give the address and the
  port, 30000 when left out. On a Teensy each program needs a port of its own. Tried with
  `can-tcp-hub` and a pretend implement, not on a tractor yet.
  (_Next beta._)<!-- next-beta #868 -->

![The VT 1 card with the gear open: ISOBUS connection on CANlink on the network, an empty address box with the example 192.168.5.126:30002, what it is for, Terminals 1, and the Connect button](./img/isobus-connection.png)

When the card says "The implement's screens are loaded, but the implement does not let them
be shown yet.", the implement is still waiting for something. If it stays like that, send a
[bug report](/screen/bug-reports/).

## Where each extra is explained

- [Field card, see-through card, rate, ground left and work time, km/h, bar
  buttons, camera pad, SIM button, diagnostics line, XTE display filter](/screen/screen-extras/)
- [Front implement round bends, S beside a fence, U-turns planned for an
  implement](/implements/front-and-trailed/)
- [Go around, low obstacles and the obstacle tools](/field/obstacles/)
- [The U-turn tab's extras, skip per field, slow down before a
  U-turn](/field/u-turns/)
- [Field tools](/field/field-tools/)
- [Steering tests](/steering/)
- [Forwards or reverse known at the start](/steering/start-direction/)
- [Colours on the Steer Response slider](/steering/tuning/#colours-on-the-steer-response-slider)
- [Map drawings](/implements/pictures/)
- [Bug report, whole day's logs, Send the Day's Work](/screen/bug-reports/)
- [The U-turn planner](/field/u-turns/#the-official-apps-u-turn-planner)
- [Headland, U-turn skip and line kept per implement](/implements/per-implement/)
- [A zone for each line](/field/line-zones/)
- [The simulator's 10x](/screen/simulator/)
