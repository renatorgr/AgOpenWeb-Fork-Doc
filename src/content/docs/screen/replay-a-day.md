---
title: Replay a day
description: Look at a day already worked again, pass by pass, with the implement's distance from its line, both rolls and what the screen said.
sidebar:
  order: 4
---

:::note[Next beta]
<!-- next-beta #767 -->

Not in the beta of 24 December 2026: it comes with the next one.
:::

**File / Application Menu › Help & Info › Replay a Day** plays a recorded day
again: where the tractor and the implement were, how far each pass was from its
line, and how much both leaned. It only reads: no setting, field or job changes.
The official app has nothing like it.

![Replay a Day with a made-up day. On the left, a small plan with the tractor in the middle of its third pass and the worked passes in green. On the right, three big numbers: Implement off its line 0 cm, Tractor roll +1.4° and Implement roll +1.4°. Under them a chart of the implement off its line and one of both rolls, then the table Results of each pass. At the bottom a play button, the speeds 1x to 30x and a time bar](./img/replay-a-day.png)

_A made-up day on a made-up field._

## What it needs

It reads what the app already keeps. Either of the two is enough, and with both
everything shows:

| Kept when                                                                                                                   | Gives                                                                    |
| --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [Implement GPS](/implements/implement-gps/) is on                                                                           | The implement's place, both rolls, and how far the line was moved for it |
| **Whole day's logs** is on in [Fork Extras](/about/fork-extras/) ([off at first](/screen/bug-reports/#the-whole-days-logs)) | The tractor's track, the field that was open, and what the screen said   |

A day recorded before this version can be replayed too.

## Pick a day

The days are on the left. Pick one, then one of its pieces: a new piece starts
after a stop of more than 5 minutes or a break in the recording.

![The list: Days recorded on the left, each with what was kept that day, and on the right the pieces of the day picked: 10:02 to 10:11, Demo field, 1.1 km, AutoSteer on 100 % of the way, with the implement's GPS](./img/replay-days.png)

## What it shows

- **The three numbers** follow the time bar. **Implement off its line** is
  measured from the pass itself: + is right of the way driven, − is left. With
  no implement GPS it is the tractor off its line.
- **The charts** show this pass, 5 minutes or everything.
- **Results of each pass**: the average off the line, the furthest, how much of
  the pass was within 5 cm, and the average rolls. Tap a row to go to that pass.
- **What the screen said**: the messages of that time. Tap one to go to it.
- **The time bar**: play at 1x, 2x, 5x, 10x or 30x, or drag it to any moment.

A pass counts from 25 m after its start, with AutoSteer on: before that the
implement is still coming in behind the tractor. With a work switch on the
implement, only the ground in work counts.

## Not while you work

On the screen in control it does not open with AutoSteer on, or with the tractor
above 2 km/h. If either happens while it is open, it closes by itself and says
why. The simulator does not count as moving. A screen that only looks can open it
whenever AutoSteer is off.

## Good to know

- The field's boundary is the one of today, not the one of that day. The
  implement is drawn as wide as the tool in use now.
- With no log of that day, the field is found by its place. If you keep a copy
  of a field, the copy may be named instead, and the screen says so.
- A long day takes a second or more to open.

:::caution[Not tried on a tablet yet]
It has been tried on a computer, with real and with made-up days.
:::
