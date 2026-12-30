---
title: Drill GPS test results
description: What the second GPS on a trailed seed drill measured while sowing - where the antennas are, how far the drill ran from AgOpenWeb's model on side slopes, the gaps and overlaps at the joints day by day, and what was found and fixed.
sidebar:
  order: 8
---

<!-- results-up-to: 2026-12-28 -->

Results from a 3 m trailed no-till seed drill with its own GPS, set up as on
[A GPS on a trailed implement](/implements/implement-gps/). Nine days of
sowing on sloping fields, eight from 3 to 16 December 2026 and one on 28 December, and
slope tests on 23, 24, 26 and 27 December, with the line shift off and on.

- **Slip**: how far the drill ran from where AgOpenWeb's trailer model puts it.
- **Line shift**: the tractor's line moved so the drill stays on its pass (**Move the
  line so the implement stays on it**). On 3 and 5 December it was replayed on a
  computer with the app's rule. From 8 December it was on in the tractor.

:::note[Put right on 30 December]
The days up to 11 December were first worked out with the drill's antenna 3 cm out of
place and the drill turning at its wheels. The tape of 26 December and the tight curves
of 27 and 28 December showed both were wrong. Every day with RTK is now measured again
from its log, **all of them the same way**. What changed is
[in this table](#what-changed-on-30-december).
:::

## All the days side by side

Straight passes on AutoSteer, from 25 m after a turn, with the drill's discs in the
ground and both receivers RTK fixed. The drill's antenna is where the
[tape](#where-the-antennas-are) puts it, 1.20 m to the right, on every day. 14, 15 and 16
December had no RTK, so they are only in the work sensor's table. From 10 December and
the morning of 11 December there are only about 5 minutes each.

### The drill itself: the same every day

![Three bar charts with one row a day. Pull to the left on level ground, in cm: 3 Dec 4.5, 5 Dec 2.0, 8 Dec 4.1, 11 Dec 4.3, 23 Dec 4.4, 24 Dec 5.0, 26 Dec 5.1, 27 Dec 3.5, 28 Dec 3.5. Slide downhill for each degree of the tractor's roll, in cm: 0.9, 1.0, 1.1, 1.2, 1.1, 1.0, 1.1, 1.1, 0.9. How far behind the drawbar pin the drill turns, in metres, discs down: 3.4, 3.4, 3.4, 3.4, 3.2, 3.6, 3.6, 3.5, 3.3, and on its wheels 4.7 every day; a dashed line marks the 4.15 m set in the app](./img/drill-gps/all-days-drill.png)

- **It pulls to the left** on level ground, whichever way it is driven: 3.5 to 5 cm, 2 cm
  in the seven minutes of 5 December. See
  [the drill pulls 5 cm to the left](#the-drill-pulls-5-cm-to-the-left).
- **It slides downhill** about 1 cm for each degree the tractor leans.
- **With its discs down it turns about 3.4 m behind the pin**, and on its wheels about
  4.7 m. The app has one length for both, 4.15 m, where the wheels are.
- A roll zero that is 0.1° out moves these numbers by 0.2 to 0.4 cm. So days that differ
  by about 1 cm are not really different.

### The slide by the tractor's roll

![Nine small charts with the same axes, one for each day: how far the drill ran from the model, in cm, against the tractor's roll in degrees. Pale dots are pieces of 5 m, the blue line their average for each degree, and the grey dashed line the average of all nine days. Every day the blue line climbs along the grey one, from about 10 cm left with the left side 6 degrees down to about level with the right side 4 degrees down. 5 Dec lies about 2 cm above the grey line, the others within about 1 cm](./img/drill-gps/all-days-slip-by-roll.png)

_Pale dots: 5 m of a pass each. Blue: their average. Grey dashes: the average of the nine
days, the same line in every chart._

### On the ground: the seed and the joints

![Three bar charts with one row a day, 5 to 28 December. The tractor's average distance from its line, in cm to the left: 0.6, 8 Dec 9.9, 10 Dec 1.2, 11 Dec morning 0, 11 Dec afternoon 1.8, 23 Dec 0.8, 24 Dec 1.5, 26 Dec 1.5, 27 Dec 1.7, 28 Dec 3.4. The seed's typical distance from its pass, in cm, with the line shift not acting and acting: 5 Dec 4.2; 8 Dec 11.9 and 7.5; 11 Dec afternoon 5.6 and 3.0; 23 Dec 3.2 and 1.8; 24 Dec 5.1 and 2.7; 26 Dec 5.3 and, with a wrong roll zero, 10.3; 27 Dec 3.7 and 1.9; 28 Dec acting 4.2. The joint between two passes, in cm: 5 Dec 3, 8 Dec 19, 10 Dec 37, 11 Dec morning 11, afternoon 3, 23 Dec 4, 24 Dec 4 and 2, 26 Dec 5 and 20, 27 Dec 1 and 1, 28 Dec 6](./img/drill-gps/all-days-on-the-ground.png)

- **With the line shift acting the seed is about half as far from its pass**: 1.8 to 3 cm
  instead of 3.2 to 5.6 cm, every day that had both and the right roll zeros but 8 December.
- **The line shift does not correct the tractor.** Of the 19 cm on 8 December and the 6 cm
  on 28 December, most is the tractor to the left of its line.
- Passes are sown in opposite directions. If the seed lands off to one side, one joint gets
  a gap and the next one an overlap: that is the size in the third chart.

| Day                | Joint   | What made the difference                                     |
| ------------------ | ------- | ------------------------------------------------------------ |
| 5 Dec              | 3 cm    | First day on the line, 9 minutes                             |
| 8 Dec              | 19 cm   | The tractor ran 10 cm left: Smart WAS learned, drill lifted  |
| 10 Dec             | 37 cm   | The board's box, with the IMU inside, tipped to the right    |
| 11 Dec (morning)   | 11 cm   | Box fixed, the old roll zero still set                       |
| 11 Dec (afternoon) | 3 cm    | Roll zero redone in the field by turning round               |
| 23, 24 and 27 Dec  | 1 to 4  | Slope tests, right roll zeros                                |
| 26 Dec             | 5 or 20 | 20 with the line shift on and a wrong roll zero in the drill |
| 28 Dec             | 6 cm    | The tractor ran 3.4 cm left of its line, both ways           |

### Back on the pass after a turn

![Dot chart with one row a day: metres after the tractor is straight on the next pass until the drill stays within 10 cm of its steady place, one dot for each turn. Medians: 3 Dec 11 m of 19 turns, 8 Dec 3.5 m of 8, 11 Dec 8 m of 18, 23 Dec 6 m of 5, 24 Dec 7 m of 7, 26 Dec 7 m of 5, 27 Dec 6 m of 3, 28 Dec 8.5 m of 12. 5 Dec has only 2 turns, 13 and 32 m. A dashed line marks 20 m; 72 of the 79 turns are before it](./img/drill-gps/all-days-after-a-turn.png)

- **In 72 of 79 turns the drill was there within 20 m**, which is what the official app's
  U-turn planner starts with as its **Settling distance**. So 20 m fits this drill.
- The seven after 20 m are also turns where the drill was there earlier and moved out again
  for a moment, over a bump or where the slope changed.
- Only turns with AutoSteer on for the 60 m after them count. More in
  [After a turn, more closely](#after-a-turn-more-closely).

### The work sensor and the drill's tilt

![Table in colour with one row a day and one column for each lean of the drill: the share of the time the work sensor read working while the drill was sowing. With one sensor, from 4 to 9 degrees left side down to 4 to 9 degrees right side down: 3 Dec 92, 99, 99, 97, 88 and 77 %; 5 Dec 99, 98, 97, 95 and 89 %; 8 Dec 96, 92, 81, 67, 59 and 47 %; 11 Dec 96, 90, 87, 76, 63 and 42 %; 16 Dec 91, 88, 74, 71, 18 and 11 %. With two sensors: 24 Dec 100 % and 98 % in the last; 26 Dec 97 to 100 %; 27 Dec 96 to 100 %; 28 Dec 100, 100, 100, 96, 91 and 75 %](./img/drill-gps/all-days-work-signal.png)

- **It should always read 100 %.** With the drill's right side down, the metering wheel's
  arm drops out of the sensor's reach.
- It got worse from day to day until 16 December. With the second sensor, from 24 December,
  it was right almost all the time, but on 28 December it was lost again when the drill
  leaned to the right.
- Where the signal was lost, the height of the drill's antenna tells whether the drill was
  down or lifted. On 16 December there was no RTK for that: its numbers are the share of
  each straight run.

### What changed on 30 December

| Number                                  | First given    | Now                  |
| --------------------------------------- | -------------- | -------------------- |
| Pull to the left on level ground, 3 Dec | 3.5 cm         | 4.5 cm               |
| The same, 5 Dec                         | 1 cm           | 2 cm                 |
| The same, 8 Dec                         | 1.7 cm         | 4.1 cm               |
| Slide for each degree, 24 Dec           | 0.7 cm         | 1.0 cm               |
| The same, 26 Dec                        | 1.4 cm         | 1.1 cm               |
| Joint, 5 / 8 / 10 Dec                   | 1 / 22 / 33 cm | 3 / 19 / 37 cm       |
| Joint, 11 Dec, morning / afternoon      | 15 / 8 cm      | 11 / 3 cm            |
| Where it turns, 3 Dec                   | 4.1 to 4.5 m   | 3.4 m down, 4.7 m up |

- **The pull to the left and the 3.4 m were there from the first day.** They were hidden:
  the antenna's place in the app was 3 cm out, and from 5 December the tool's offset had
  the tractor drive 4 cm to the right.
- The slide did not change from day to day, as this page once said of 26 December.
- **What stays the same**: that the drill slides downhill, that the line shift helps, the
  causes of the bad joints of 8 and 10 December, the 20 m after a turn, and everything of
  the days without RTK (14, 15 and 16 December).

## Where the antennas are

![Top view to scale of the tractor and the trailed seed drill. The tractor's two antennas are on the cab roof, 1.50 m apart, 2.80 m high and 0.87 m ahead of the rear axle. The drawbar pin is 1.70 m behind the rear axle. The drill's working line is 2.55 m behind the pin and its wheels 1.60 m further back, so the trailing hitch is 4.15 m. The drill's two antennas are on its handrail, 2.44 m apart and 2.14 m high, 3.72 m behind the pin, the right one 1.20 m and the left one 1.24 m from the pin's line. A cross marks where the drill turns with its discs in the ground, about 3.4 m behind the pin. Below, the settings since 28 December in Vehicle, Tool and Implement GPS.](./img/drill-gps/antennas.png)

**Measured with a tape on 26 December**, from the middle of the drawbar pin: 3.91 m
to the drill's right antenna and 3.92 m to the left one, 2.46 m to the last front
disc on each side. So the right antenna is 1.20 m right of the pin's line, not
1.17 m as it was set until then, and the discs are in line with the pin.

On 28 December it was set right in the app. The logs of the days before are worked out
again with it.

## 3 December: 72 minutes of sowing

- The steeper the side slope, the further the drill slid downhill: about
  0.9 cm for each degree of the tractor's roll.
- On level ground the drill ran 4.5 cm left of the model. It is real: see
  [below](#the-drill-pulls-5-cm-to-the-left). No tool offset was set that day, so it was
  also that far left of its pass.
- **The line shift, replayed on a computer** on the logs of 3 and 5 December, with every
  measure right:

|                                       | 3 Dec 2026                        | 5 Dec 2026                 |
| ------------------------------------- | --------------------------------- | -------------------------- |
| Sowing measured                       | 72 min, 7.9 km of straight passes | 7 min, 890 m on two passes |
| **Without (as sown)**                 |                                   |                            |
| Drill's average offset from the model | 4.6 cm left                       | 2.1 cm left                |
| More than 5 cm off                    | 51.0 % of the time                | 17.7 % of the time         |
| More than 10 cm off                   | 12.9 % of the time                | 1.2 % of the time          |
| **With line shift (replayed)**        |                                   |                            |
| Drill's average offset from the model | 0.4 cm left                       | 0.2 cm left                |
| More than 5 cm off                    | 15.5 % of the time                | 4.7 % of the time          |
| More than 10 cm off                   | 4.0 % of the time                 | none                       |

_Here the first metres after a turn count too. Both days use the tractor's roll zero found
from the field (about −1.1°, see [below](#the-tractors-roll-zero)) and the drill's of 8
December._

## 5 December: a short second test

- The drill slid to the lower side both ways, about 1 cm for each degree.
- On level ground it ran 2 cm left of the model (4.5 cm on 3 Dec).
- That day the tool was set 4 cm to the left for the first time (**Tool › Offset**), so the
  tractor drove 4 cm to the right. The drill then ran on average 2 cm to the right of its
  pass.
- Seven minutes on two passes is a first look, not a result.

## 8 December: first day with the line shift on

- The drill slid downhill about 1 cm for each degree of side slope, as on 3
  and 5 Dec. On level ground it ran 4 cm left of the model.
- **Leaving out the tractor's own error**, the drill was more than 5 cm from its pass 16 %
  of the time with the line shift at 0, 13 % as driven with it, and it would have been 9 %
  with it measuring all the time (replayed, with every measure right).
- The line shift moves the line only from a measure it trusts: both receivers
  RTK fixed with fresh corrections, and the drill in work. That day the
  tractor's corrections were too old for 57 % of the sowing time and the work
  sensor read "lifted" for 26 % of it, so it measured only 31 % of the time.
- The bigger error was the tractor: on straight passes it ran 9 to 10 cm left
  of its line both ways, while AutoSteer asked about 1.5° right. The evening
  before, **Smart WAS** had moved the wheel angle sensor's zero by 1.5°,
  learned on short runs on a slope with the drill lifted. On 5 Dec, with the
  drill sowing on the same line, the tractor ran on its line.
- For a few minutes after the app was restarted, the drill's receiver had no
  RTK and the map drew the drill up to 1.5 m aside. Since then the drill is
  drawn from its GPS only with RTK.

## 9 December: the steering zero, drill up or down

Smart WAS run again on the same tractor, at the end of the day:

- With the drill lifted it found the zero nearly right: 0.15° off. With the
  drill down and sowing it found it 1.41° off (761 readings). So the angle
  that drives the tractor straight changes by about 1.5° with the drill's
  pull: about 10 cm sideways.
- Earlier that day it had left out every reading while the internet in the
  cab was down and the receiver kept its RTK fix on old corrections.

Since then **Smart WAS** learns only on straight stretches, keeps the readings
taken on old corrections, and each implement can keep its own steer angle for
work: see [Smart WAS Calibration](/steering/tuning/#smart-was-calibration).

## 10 December: the board's box tipped over

- The tractor was on its line: 1.5 and 0.8 cm off its line, the two ways.
- But the real drill ran 14 to 17 cm to the **right** of the model in **both**
  directions, and the joints were about 37 cm.
- The tractor's roll read about 6° too much: the box of the AiO board, with
  the IMU inside, had tipped to the right. The roll brings the position down
  from the antennas, 2.80 m high, to the ground, so the real tractor ran about
  25 cm to the side of where the app put it, and the drill with it.
- When the roll is off the same way in both directions, check how the board's
  box is fixed first.

## 11 December: box fixed, roll zero redone

- **Morning**, box fixed but the old roll zero (−1.1°) still set: the drill
  ran 7.6 and 11.4 cm **left** of the model, the two ways; joints about 11 cm.
- After lunch the tractor's roll zero was found again by turning round on
  the same spot (see [Roll zero by turning round](/steering/roll-zero/)): the
  roll read −2.94° one way and +1.53° the other, so the zero is −0.71°.
- **Afternoon**: on the main line the drill ran 5.5 and 2.5 cm left of the model, the two
  ways, and the tractor about 2 cm left of its line both ways. The 4 cm to the right that
  the tractor drove for the tool's offset made up for most of it: joints about 3 cm.
- The tractor's corrections were older than 5 s for 60 to 73 % of the driving
  time, so the line shift acted only 22 to 33 % of the time. With fresh
  corrections it acted 84 to 96 % of the time and the joints were under
  1 cm; with old ones, about 4 cm.
- **The work sensor** lost the metering wheel's arm more and more as the drill leaned to the
  right (see [the table](#the-work-sensor-and-the-drills-tilt)). 1.24 ha of the 6.2 ha sown
  that day (20 %) was left off the map and painted back afterwards from the GPS logs.

## 14 December: sowing without RTK

No RTK corrections reached the tractor all afternoon (13:22 to 18:55): the
receivers worked on their own, with no fix better than plain GPS.

- AutoSteer was on for half the driving time (2.3 of 4.6 h). Working speed
  was about 6.8 km/h.
- The work sensor flickered all day: 11,408 changes in the day's log. The app
  painted 3.58 ha; painted again from the drill's log, 5.34 ha. 61 gaps
  (0.36 ha) are still left; in the two biggest the sensor read "lifted" the
  whole time.
- **The position was off by about 1.4 m.** The holes left round 24 trees in
  the sown passes sat 1.4 m north and 0.2 m east of where the field's
  obstacles have them (median), the same driving either way along a pass. So
  it is an offset of the position without RTK, not a delay. The trees were
  drawn from a photo, which may itself be about 1 m off.
- **AutoSteer swung more on its line.** Over 7.6 km of straight passes, the
  distance from the line changed by 12.8 cm within 20 m (median; 6.5 cm on
  11 Dec with RTK) and crossed from one side to the other 9.2 times every
  100 m (2.4 with RTK). Standing still, the position wandered 15 to 50 cm in
  2 to 3 minutes. In the field the joints overlapped one way and left gaps of
  20 to 30 cm the other.
- The roll read −0.61° one way and +0.42° the other: the roll zero and the
  board's box were still right.
- The drill's height from its own GPS (its altitude less the tractor's): only
  the quick step as it is lowered or lifted can be read, about 0.32 m. Without
  RTK the slow difference drifts by up to 0.5 m a minute.
- The pressure kickout (the driver turning the steering wheel) took AutoSteer
  off 142 times. 99 of
  them were mid-pass on straight passes, and 62 of those had a tree within
  3 m of the way ahead in the next 30 m: the driver steering round trees that
  were not marked as obstacles. 31 came with the wheels turned more than 8°,
  and 11 in automatic U-turns (21 U-turns started, about 7 finished).

![Six zooms, each 30 by 30 m, round three trees in the sown passes. Green is what the app painted, blue what the drill's log adds, and a red outline is the tree as the field's obstacles have it. Not moved, each hole in the paint sits beside its outline; moved 1.4 m south and 0.2 m west, the holes sit on the outlines](./img/drill-gps/tree-holes-14-dec.png)

_Left of each pair the paint as logged, right of it moved 1.4 m south and
0.2 m west: the holes the trees left then sit on their outlines._

## 15 December: the U-turn planner, still without RTK

The first day on the beta of 15 December, with the official app's U-turn
planner (**Settling distance** 20 m, radius 8 m). Again no RTK corrections
all afternoon (13:03 to 19:21).

- AutoSteer was on for 2.6 of the 5.6 h of driving (47 %). Sowing took 3.6 h
  at about 6.9 km/h.
- The work sensor changed 12,794 times. With the drill lifted it stayed
  steady (0.44 short blips every 100 m in the U-turns). With the drill down it
  blipped 7.5 times every 100 m, and on some passes it read "lifted" most of
  the time, so whole passes were not painted.
- Painted again from the logs, the field (14 and 15 Dec) went from 9.90 ha
  on the app's map to 12.15 of 14.31 ha, with the single strips the driver
  marked as sown. Outside the obstacles, 1.22 ha is left.
- The app paints only inside the boundary. With the position 1.4 m north,
  sowing along the north fence fell outside it and was not painted.
- **The position offset did not change**: the holes round 25 trees sat 0.61
  m east and 1.31 m north of the drawn trees (median). Over both days, 55
  trees: 0.43 m east and 1.36 m north.
- **The planner's U-turns**: 10 were driven to the end, all asked for with
  the U-turn button, all on AutoSteer, skipping 5 passes. 4 automatic ones
  did not finish: one began in the headland at a pass end and the planner
  answered **No turn was found in the time allowed**; the other three were
  stopped by the pressure kickout 2 to 3 s after the turn began.
- After 6 of those turns the drill landed 0.62 m off its pass (median) and
  was within 10 cm after 18.8 m (median; 25.8 m at most). The tractor was
  within 10 cm after 11.7 m. That fits a **Settling distance** of 20 m; a
  firm answer still needs RTK on both receivers.
- The pressure kickout took AutoSteer off 150 times.

## 16 December: the work sensor and the drill's tilt

The same beta, again without RTK all day, on a 3.8 ha sloping field with
trees.

- **The work sensor reads "lifted" once the drill's right side is about 2°
  down.** On straight runs along the passes, on AutoSteer at sowing speed, the
  share of each run it read "working" (by length) was 0.91 with the left side
  4 to 9° down (8 runs), 0.88 at −4 to −2° (34 runs), 0.74 at −2 to 0° (26
  runs) and 0.71 at 0 to +2° (15 runs), then only 0.18 at +2 to +4° (3 runs)
  and 0.11 at +4 to +9° (4 runs).
- At the top of the field, driving south with the drill 4 to 5° right side
  down, whole passes sown between 14:19 and 14:36 were not painted.
- Painted again from the logs: short gaps of up to 40 m between "working"
  readings on straight runs (1,268 filled, 145 left) added 0.40 ha, and 9
  whole runs with the drill right side down added 0.075 ha. Inside the
  boundary the map went from 1.98 to 2.45 ha.
- The same as on 11 December, only sharper: the sensor must see the arm at
  its lowest working position.

## 23 December: a slope test with RTK on both

A short test, not a day of sowing: a line of about 90 m, up and down the
slope, driven five times on AutoSteer at about 7 km/h. Both receivers were RTK
fixed on every pass, on the beta of 22 December.

| Pass and way driven       | Line shift | Drill from its line | More than 5 cm off |
| ------------------------- | ---------- | ------------------- | ------------------ |
| 1L, D to C (driven twice) | off        | 0.3 cm right and 0  | 2 and 1 %          |
| 1L, D to C                | on         | 0.1 cm right        | 0 %                |
| 1R, C to D (driven twice) | off        | 3.5 and 4.3 cm left | 25 and 40 %        |

- **The same slide as before**: 1.1 cm downhill for each degree of the tractor's
  roll. With no roll the drill ran 4.4 cm left of the model.
- The ground was not level sideways either: the tractor's roll went from 4°
  left side down to 3° right side down. So the drill slid on a line that runs
  straight up and down the slope too.
- The same pass driven twice gave the same result within about 1 cm.
- The tractor was 0.4 to 2.0 cm left of its line.
- C and D are the two ends of the line. Pass 1R is measured on the first 50 m from C.
- **The line shift, on for one pass**: over the first 15 m the tractor moved
  4.5 to 6.4 cm to the right, but the drill followed only 0.8 to 2.4 cm, about
  a third. It was the third time over that pass, so this does not show
  what the line shift does on fresh ground: the next day's test does.

### Corrections from the farm's own base, by radio

No internet was needed for the RTK: the corrections came from the farm's own
base station (a u-blox X20P) by radio. The tractor's board shares them with the
drill's.

- With all the satellite systems on, about half of the messages arrived
  broken, 10 m from the base: too much data for the radio as it was set.
- With only three RTCM messages left (1005, 1074 and 1094: the base's place,
  GPS and Galileo, 389 bytes/s in all) the errors stopped: 0 or 1.
- The drill's F9P receiver still had no RTK then, with whole messages
  arriving. It got it after the same messages were also switched off on the
  base's USB port. The tractor's UM982 did not mind.
- From then until the base was switched off, about half an hour later, both
  receivers were RTK fixed all the time. The corrections were 0.7 s old
  (median), 2.2 s at most, with the tractor up to 280 m from where it started.

## 24 December: the line shift off and on, on a side slope

The test the day before asked for: five lines, straight and curved, 18 passes,
each driven once with **Move the line so the implement stays on it** off and
once with it on. About 7 km/h, both receivers RTK fixed all the time from the
farm's own base, on the beta of 24 December.

**After the first 25 m of each pass, the drill stays on its line with the
option on**: more than 5 cm off for 9 % of the way instead of 26 %, and more
than 10 cm off for 0 % instead of 2 %. That is by the drill's own GPS, with its
antenna where the tape puts it.

| Ground (the tractor's roll) | Average, off | Average, on  | Over 5 cm, off | Over 5 cm, on |
| --------------------------- | ------------ | ------------ | -------------- | ------------- |
| Left side down, 3° or more  | 5.5 cm left  | 1.3 cm right | 59 %           | 15 %          |
| Less than 3°                | 1.5 cm left  | 0.7 cm right | 17 %           | 7 %           |
| Right side down, 3° or more | 0.4 cm left  | 0.5 cm left  | 1 %            | 5 %           |
| **All passes**              | 2.4 cm left  | 0.7 cm right | 26 %           | 9 %           |

_Left out: the first 25 m of each pass, a move round an obstacle and a bump._

- With the right side down there was next to nothing to correct: the slide to the
  right and the drill's own pull to the left nearly cancel out.
- **The slide**: 1.0 cm downhill for each degree of the tractor's roll, and 5.0 cm to the
  left with no roll, whichever way it is driven.
- The side slope, from the tractor's roll both ways: 8 % on average on the
  steepest line, up to 11 %, and 3 % on the flattest.
- **In a bend** the drill in the ground turns about 3.6 m behind the drawbar
  pin, not the 4.15 m set. In a bend of 47 m radius its discs ran about 3 cm outside the
  model. On a straight pass it changes nothing. The tighter curves of
  [27 December](#where-the-drill-turns-in-the-ground) give 3.3 m, a surer number.
- The line moved up to about 12 cm once settled, never near its 20 cm limit.
- The second drive over a pass ran on opened ground, and there the drill
  followed only 56 to 95 % of the tractor's move. On three of the five lines
  the option was on in that second drive.
- On that opened ground the drill ran to the left nearly as much as on the
  first drive: 0.5 cm less (± 0.2 cm), with the tractor in the same place (16
  passes, without line C-D). The discs partly followed the slots of the first
  drive, so this does not tell how the drill runs on worked ground.
- On the first two passes (line C-D, option on) the tractor's roll read 0.3 to
  1.6° less than later on the same ground: its board was adjusted after them.
  Without that line the result holds: over 5 cm for 7 % of the way instead of 28 %.

### By kind of line

The same passes, after the first 25 m, line by line. The typical distance is the
root mean square: it counts the average and the swing together.

| Line                  | Side slope | Passes | Typical distance, off | Typical distance, on |
| --------------------- | ---------- | ------ | --------------------- | -------------------- |
| Straight              | 8 %        | 4      | 5.9 cm                | 2.5 cm               |
| Straight              | 3 %        | 2      | 2.8 cm                | 3.8 cm               |
| Curve of 100 m radius | 5 %        | 4      | 2.8 cm                | 2.1 cm               |
| S-bend of 47 m radius | 7 %        | 4      | 4.4 cm                | 3.1 cm               |
| S-bend of 47 m radius | 4 %        | 4      | 4.7 cm                | 3.0 cm               |
| **All**               |            | 18     | 4.4 cm                | 2.9 cm               |

On the flattest line the drill was 1 cm further off with the option on. That is line
C-D, the one with the tractor's roll reading low.

### In the bends the tractor runs outside its line

On the two S-bends (47 m radius) the tractor ran outside every bend, and the drill behind
it stayed close to the line. How far outside, in the bends, against the average of the
whole line:

| Line        | Tractor, option off | Drill, option off | Tractor, option on | Drill, option on |
| ----------- | ------------------- | ----------------- | ------------------ | ---------------- |
| S-bend, 7 % | 9.2 cm              | 1.0 cm            | 9.4 cm             | 1.7 cm           |
| S-bend, 4 % | 8.3 cm              | 2.4 cm            | 7.3 cm             | 1.5 cm           |

- A trailed drill cuts the corner: by its lengths, this one runs about 10 cm inside the
  tractor's track in a bend of 45 m radius. The two errors nearly cancel out.
- **That is luck, nothing in the app does it.** With steering that keeps the tractor exactly
  on the bend, this drill would run about that much inside it. That is worked out, not
  measured.
- The tractor turned 0.79 times as much as its wheel angle says it should. The tyres giving
  way or the scale of the angle sensor: not known which.

### On ground driven once

In this test every strip was driven twice. The sowing days before it have none of
that: on 8 and 11 December each strip was driven once, both receivers with RTK.
This is how far the drill ran off its pass there because of the slide, after the first 25 m of straight passes, with the shift at 0 and with it working:

| Ground (the tractor's roll) | Shift   | Measured | Average      | Typical | Over 5 cm |
| --------------------------- | ------- | -------- | ------------ | ------- | --------- |
| Left side down, 2° or more  | at 0    | 1,105 m  | 4.0 cm left  | 4.7 cm  | 29 %      |
| Left side down, 2° or more  | working | 350 m    | 1.7 cm right | 2.5 cm  | 3 %       |
| **All**                     | at 0    | 3,160 m  | 1.2 cm left  | 3.6 cm  | 15 %      |
| **All**                     | working | 730 m    | 1.9 cm right | 2.5 cm  | 3 %       |

- So on ground not opened before, the drill follows the line that was moved for
  it.
- The tractor's own distance from its line is not in these numbers. In the test
  of 24 December it is.
- The 4 cm to the right that the tractor drove for the tool's offset is in them. With the
  shift working the drill ends up about 2 cm to the right because of it: with the shift on
  the offset should be 0.
- This was not a test made for it: the shift was at 0 only while the RTK
  corrections were old, and in other places of the field.

### The drill pulls 5 cm to the left

A slide down the slope changes side with the way driven. This does not: on level
ground the drill runs to the left of the tractor's track both ways, every day
measured.

The numbers of each day are in [the first chart](#the-drill-itself-the-same-every-day): 3.5
to 5 cm, from the first day of sowing to the last. On 27 December the drill's roll zero was
found again and came out 0.4° from the day before. That alone is 1 cm at the discs.

At first it was given here as 3 cm, and perhaps only a wrong measure. **It is
real**, and three things say so:

- **The tape** ([the measures](#where-the-antennas-are)) puts the antenna 3 cm
  further right than it was set, so the drill is further left than it was thought
  to be, not nearer.
- **The drill's own heading**, from its two antennas, points 1.1° to the right of
  the way it moves, on level ground. It runs a little sideways, and 1.1° is 4.9 cm
  at the discs. No roll zero comes into that.
- **New roll zeros** on both machines on 26 December did not change it.

Why it pulls is not known. Its two rows of discs are angled opposite ways, and the
back row has the longer arm to the pin, but with the same force on every disc that
gives only about 0.3°.

The springs that press the discs down were measured too, on 4 of the 19 discs, with the
drill in the ground. The back row presses a little harder than the front one. With that,
the two rows explain about 2 of the 5 cm, not all of it. What is left to look at is the
angle of the discs: a few tenths of a degree between the rows would be enough.

**It hid behind another setting.** From 5 December the tool was set 4 cm to the left (**Tool ›
Offset**), and the tape says its discs are in line with the pin. So the tractor
drove 4 cm to the right of the line, and that made up for most of the pull by luck.
For this drill:

- Line shift **on**: offset 0. The line shift takes care of the pull.
- Line shift **off**: 4 cm to the left, which leaves the drill about 1 cm off on
  level ground.

**To check yours**, with two antennas on the implement: measure from the middle of
the pin to each antenna. The right one's place, in metres to the right of the pin's
line, is half the distance between the two, plus (right² − left²) divided by twice
that distance. Here: 1.22 + (3.91² − 3.92²) / 4.88 = 1.20 m. A mistake of 1 cm with
the tape is 1.6 cm in the answer.

### The first 25 m after a U-turn

There the option did harm. The drill was still swinging in behind the tractor,
the option took that swing for a slide, and moved the line the wrong way.

![Two charts: the drill's distance from its line over the first 60 m of the two worst starts, option off in orange and on in blue. Left, a straight line: with the option off it settles about 2 cm left after 8 m; with it on it goes to 18 cm left between 8 and 15 m and joins the other after 23 m. Right, a curved line: with the option off 7 cm right, then 11 cm left at 12 m; with it on 25 cm right at 2 m, then 16 cm left at 14 m, together again from 22 m](./img/drill-gps/slope-pass-start-24-dec.png)

- In 20 of the 36 starts the shift (or, with the option off, what it would have
  been) was more than 5 cm away from where it settled later, between 4 and 16 m
  into the pass.
- In 7 of the 18 passes the drill was then further off than with the option
  off, by more than 1 cm. The worst one: 18 cm left instead of 2 cm, for about 15 m.
- From 10 to 25 m into the pass the typical distance from the line was 8.9 cm with
  the option off and 8.5 cm with it on: far off both ways.
- With the option off, the drill was typically 30 cm away from where it settled
  later at 5 to 10 m, 10 cm at 10 to 15 m, 4.2 cm at 20 to 25 m, and about 3 cm
  from 30 m on. The worst starts weigh most in that: half of them were within 10 cm
  after 7 m.

**What changed after the test**, in the beta of 26 December: in the first 15 m of
a pass the slide is no longer measured. It comes from the tractor's roll, learned from the slides measured before (see
[Move the line](/implements/implement-gps/#move-the-line-so-the-implement-stays-on-it)).
Replayed on a computer on the logs of three days, how far the shift in the first
25 m was from what the next 35 m needed:

| Day    | Starts | Before, average (worst) | Now, average (worst) |
| ------ | ------ | ----------------------- | -------------------- |
| 8 Dec  | 11     | 4.6 cm (18.5 cm)        | 2.1 cm (5.9 cm)      |
| 11 Dec | 8      | 3.4 cm (14.7 cm)        | 2.3 cm (6.6 cm)      |
| 24 Dec | 36     | 4.4 cm (16.6 cm)        | 2.3 cm (9.9 cm)      |

The 15 m were chosen on these same days, so this is not a test of its own, and a
replay does not show how the drill follows the line. It was driven for the first
time on [26 December](#26-december-slope-and-settling-each-pass-driven-once), but
with a wrong roll zero in the drill, so how well it works in the field **is not
known yet**.

## 26 December: slope and settling, each pass driven once

Four other lines, 16 passes, each driven once at about 7 km/h, on the beta of 26
December. Both receivers were RTK fixed all the time. The roll zeros of the
tractor and of the drill were found again by turning round just before, the
drill's with its discs in the ground, as at work.

**The drill's roll zero was changed by accident.** Two minutes into the test, a
touch on the **Zero roll (on level ground)** button set it from −0.06° to −3.79°,
and it stayed so to the end. The numbers here use the drill's place worked out again
from the logged roll with the right zero, and with the antenna where the tape puts
it. With the app's own settings, that calculation gives the app's own place within 2
mm. Since then the button [asks first](/implements/implement-gps/#in-agopenweb).

### The slide

| Line                  | Side slope | Slip one way | Slip the other way |
| --------------------- | ---------- | ------------ | ------------------ |
| Straight              | 0 to 3 %   | 4.5 cm left  | 6.1 cm left        |
| Straight              | 7 to 8 %   | 2.4 cm right | 6.7 cm left        |
| S-bend of 47 m radius | 4 to 9 %   | 0.7 cm left  | 11.9 cm left       |
| Curve of 100 m radius | 9 to 12 %  | 14.2 cm left | 5.4 cm right       |

- **1.1 cm downhill for each degree** of the tractor's roll, the same as on the other days,
  and 5.1 cm to the left with no roll, both ways, with new roll zeros. See
  [The drill pulls 5 cm to the left](#the-drill-pulls-5-cm-to-the-left).
- With the option off, this is how far the drill ran off its line, 7 cm on average.
  It is the slip, the tractor's own distance from its line, the 4 cm to the right
  that the tractor drove for the tool's offset, and on the curve about 5 cm that a
  trailed drill runs inside the bend:

  | Line               | One way    | The other way |
  | ------------------ | ---------- | ------------- |
  | Straight, 0 to 3 % | 1 cm left  | 4 cm left     |
  | Straight, 7 to 8 % | 7 cm right | 6 cm left     |
  | S-bend, 4 to 9 %   | 3 cm right | 8 cm left     |
  | Curve, 9 to 12 %   | 14 cm left | 11 cm right   |

- On the steepest line, the curve, about 9 and 6 cm of it were the tractor's own
  distance from its line, which **Move the line so the implement stays on it** does
  not correct.
- **This is no test of the option.** By the app's own reading it held the drill
  within 1 cm of its line on 7 of 8 passes. But that reading had the wrong roll
  zero: the drill was really 9 to 13 cm to the right of its line on seven passes,
  and 3 cm on the other. With every setting right it would have been about 2.5 cm
  off on average: that is worked out, not measured. For off against on, see
  [24 December](#24-december-the-line-shift-off-and-on-on-a-side-slope) and
  [27 December](#27-december-the-line-shift-off-and-on-also-in-tight-curves).

### Settling after the U-turn

Measured on 12 of the passes, from where the tractor was within 30 cm of its pass
to where the drill was within 10 cm of its steady place. On 6 of them the discs
went down early, as soon as the tractor was straight on the pass. On the other 6
the drill stayed on its wheels to the start of the measured part, and it is
measured against its own place on the wheels. Four passes are left out, for a stop
at the start or a late joining.

- **9 of the 12 took 10 m or less.** The other three took 21, 21 and 35 m.
- On its wheels it settled sooner, 4 m against 9.5 m (medians). But lowering the
  discs then moved the drill about 6 cm to the left, so waiting to lower them
  gained nothing.

## 27 December: the line shift off and on, also in tight curves

Three new lines, on ground not driven the day before: 12 passes at about 7 km/h, two on
each line with **Move the line so the implement stays on it** off and two with it on.
Both receivers were RTK fixed all the time, on the second beta of 27 December. The
drill's roll zero was found by turning round just before the first pass and was not
touched after it, so this time the option was tested with the right zero. The tractor's
roll went from −5° to +6°.

**With the option on the drill stayed nearer its line, on all three lines**: more than
5 cm off for 16 % of the way instead of 26 %. The typical distance:

| Line                   | Option off | Option on |
| ---------------------- | ---------- | --------- |
| Straight               | 3.8 cm     | 2.3 cm    |
| Curve of 100 m radius  | 2.7 cm     | 1.9 cm    |
| S-curve of 30 m radius | 7.1 cm     | 5.3 cm    |
| **All**                | 5.1 cm     | 3.7 cm    |

![Two charts. Left, the drill's typical distance from its line in cm, option off and on: straight across the slope 3.8 and 2.3, curve of 100 m radius 2.7 and 1.9, S-curve of 30 m radius 7.1 and 5.3. Right, what is left over after the slip by roll, in cm, for each drawbar length tried in the trailer model from 2.4 to 5 m: on the 30 m curves a sharp V with its lowest point, 1.7 cm, at 3.3 m, and 6.2 cm at 4.15 m, the wheels, which the app uses; on the straight line and the 100 m curve the lines are nearly flat](./img/drill-gps/slope-and-length-27-dec.png)

_The option is **Move the line so the implement stays on it**. Only the middle of each
pass is measured, from about 45 m after its start: the U-turn and the lowering are out._

- **The slide**: 1.1 cm downhill for each degree of the tractor's roll, and about 3.5 cm to
  the left with no roll, the same on the three lines.
- The tool was still set 4 cm to the left, which makes up for most of
  [the drill's own pull](#the-drill-pulls-5-cm-to-the-left). So the option off looks better
  here than it is. With an offset of 0 and the antenna's right place, it would have been
  about 7 cm off and 4 cm on: that is worked out, not measured.
- **The wheels** reached the angle AutoSteer asked for about 0.3 s later, and on average
  within 0.1°. That is the new `wheel_angle` column of the day's file.
- In the 30 m curves the tractor ran about 12 cm outside its line, both ways round. As on
  [24 December](#in-the-bends-the-tractor-runs-outside-its-line), that makes up for part of
  what the drill cuts inside.

### Where the drill turns, in the ground

A trailer model followed the pin with every drawbar length from 2.4 to 5 m. The one that
fits the drill's own GPS best is where the drill really turns.

- **With its discs in the ground, this drill turns 3.3 m behind the pin**, not at its
  wheels, 4.15 m behind it. On the 30 m curves 3.3 m leaves 1.7 cm unexplained, and 4.15 m
  leaves 6.2 cm.
- The straight line and the 100 m curve can't tell the lengths apart: there it makes
  no difference.
- **The older days say the same.** Their logs, looked at again, give 3.4 m on 3, 8 and 11
  December too, and 4.7 m with the drill on its wheels, on all nine days.
- The app has one length for the drill, up or down, and it is set to the wheels
  (**Tool › Hitch**). So in tight curves the drill in the ground runs up to several
  centimetres from where the model puts it.

### Would the right length alone help? No

The 12 passes were played again on a computer, with the app's own rule and 3.3 m in place
of 4.15 m. That is a replay, not a drive.

- **The drill would stay as far from its line as before**: the same on the straight line,
  0.6 cm worse on the 100 m curve and 0.2 cm better on the 30 m curves.
- The reason is two errors that nearly cancel out. In the 30 m curves the tractor ran
  12 to 17 cm outside its line, and the drill cuts in by about 12 cm.
- So putting only one right makes it worse: with the drill's cut alone put right, the
  drill would be about 14 cm off in those curves, not 6 cm.
- The tractor turns less than its wheel angle says: 0.84 times with the drill's discs in
  the ground, 0.90 times with the drill lifted. Whether the tyres slip or the wheel angle
  reads too much is not known.
- **In the simulator**, a tractor made to turn and slide like the real one, with
  the length, the tractor and the curve all put right, took the drill from 3.6 to 2.4 cm in
  30 m curves at 7 km/h, and from 5.8 to 2.6 cm at 10 km/h.

This is not in the app. The curves of 22.5 m radius have to be driven first.

A tighter S-curve, of 22.5 m radius, was started and not finished: in its first bend, beside
a hard boundary, the U-turn planner took the pass as ended and went to the next one. The
planner is the official app's. The case was
[reported there](https://github.com/AgOpenGPS-Official/AgOpenWeb/issues/1237), and
[the fault is put right](/field/u-turns/#the-official-apps-u-turn-planner) in both apps.

## 28 December: a day of sowing, with tight bends and mud

Not a test but a day's work: 2.2 ha, each strip sown once, about 7 km/h, 7.9 km with the
discs in the ground. **Move the line so the implement stays on it** was on all day.
For the first time every setting was right from the start: the antenna at 1.20 m, the
tool's offset at 0 and the drill's roll zero as found the day before. Corrections came from
the farm's own base, by radio.

- **In tight bends too, the drill in the ground turns 3.3 m behind the pin** (3.31 m over
  the whole day, the same to the left and to the right). There were 774 m sown in bends of
  10 to 30 m radius, by hand. This is how the drill follows the tractor, not how AutoSteer
  drives such a bend.
- With 4.15 m the model was typically 10.5 cm wrong in bends of 10 to 20 m radius, and with
  3.3 m 3.4 cm. In bends of 30 to 60 m, 8.0 and 2.5 cm.
- **Most of the swing after a turn was the wrong length** in the model, not the drill
  settling: in the first 5 m the drill was 9.8 cm off the model with 4.15 m and 3.0 cm
  with 3.3 m.
- **The slide** on straights: 0.9 cm downhill for each degree of the tractor's roll, and
  3.5 cm to the left with no roll.
- **The line shift** left 1.4 cm of that slide, and hardly ever more than 5 cm (2.2 km of
  straights with AutoSteer, from 25 m after a turn). The option was never off that day, so
  there is no other half to compare with.
- **The tractor itself ran 3.3 cm to the left of its line**, both ways. On 23 to 27
  December that was 0.3 to 1.4 cm. The line shift does not correct it, so the drill ran to
  the left with the tractor.
- **Mud** made a big difference where the drill sank: see [below](#in-the-mud).
- **Uphill** the drill read about 0.2 cm further left for each 1 % of climb, on all four
  days looked at. Why is not known: a roll sensor turned a little in its mount on the
  tractor would do the same.

### In the mud

**Where the drill sank, it slid down the slope.** Five lines side by side show it: the
same turn before them, the same way, AutoSteer on, and the tractor leaning 4 to 6° to the
right. In two of them the drill sank. From 6 to 30 m after it went down:

|                                   | Two lines where it sank | Three lines beside them |
| --------------------------------- | ----------------------- | ----------------------- |
| Slowest                           | 1.9 and 2.5 km/h        | 6.1 to 7.1 km/h         |
| Drill off the model, typical      | 10 and 13 cm            | 2 to 4 cm               |
| Drill off the model, at most      | 19 cm                   | 4 to 6 cm               |
| Tractor off its own line, at most | 28 and 46 cm            | 6 to 13 cm              |

![Two charts against the metres since the drill went down, 0 to 60. Above, the drill's distance from the model, up being down the slope: the two lines where it sank rise to 18 or 19 cm between 10 and 25 m and are back near 0 from about 35 m; the three lines beside them stay between 6 cm one way and 5 cm the other. Below, the speed: down to about 2 km/h on the two lines, 6 to 8 km/h on the others](./img/drill-gps/mud-28-dec.png)

_The model has the 3.3 m and the slip by the tractor's roll in it, so this is what the mud
added._

- About 35 m after the start both lines were normal again.
- In the other muddy places the drill was only 2 to 3 cm off the model.
- **The work sensor lost its signal there**, with the drill still down in the mud: 108 m,
  about 0.03 ha, which is not in the 2.2 ha.
- So a log must not be read by the work signal alone. This page first said that mud made
  no difference, because the metres with no signal had been left out. The height of the
  drill's antenna tells the two apart: about 40 cm higher when the drill is lifted.

## Other things the logs showed

### In the U-turns

In the U-turns the drill is lifted, on its wheels, and there it turns **about 4.7 m behind
the pin**, on all nine days. The app has 4.15 m. So the real drill runs **inside** the
model's path: about 10 cm on average in turns and bends under 40 m radius (3, 8 and 11
Dec), and up to 47 cm on the first morning.

With its discs down it is the other way round: it turns 3.4 m behind the pin and runs
outside the model's path. Typical distance from the model in bends under 60 m radius, with
the discs down:

| Day    | Bends measured | With 4.15 m (the app) | With 3.3 m |
| ------ | -------------- | --------------------- | ---------- |
| 3 Dec  | 2.1 km         | 9.3 cm                | 4.3 cm     |
| 8 Dec  | 0.6 km         | 8.4 cm                | 3.9 cm     |
| 11 Dec | 1.9 km         | 7.4 cm                | 3.2 cm     |
| 24 Dec | 0.9 km         | 4.1 cm                | 2.7 cm     |
| 26 Dec | 0.2 km         | 3.8 cm                | 2.9 cm     |
| 27 Dec | 0.3 km         | 5.6 cm                | 2.6 cm     |
| 28 Dec | 1.8 km         | 9.0 cm                | 3.2 cm     |

_The slip by the tractor's roll is already taken out. On 5 and 23 December there were too few
bends. The wheels are 4.15 m behind the pin: why it turns further back than that
on them is not known._

### After a turn, more closely

How far the tractor drives after a U-turn lands before the drill is back on
its pass: the official app's U-turn planner calls it the **Settling
distance** (on **Configure Tool… › U-Turn**, called Extension before; 20 m at
first). Measured on
14 December from 47 turns of 3 to 11 December, with AutoSteer on for the
60 m after each landing (U-turns by the method before the planner, radius
7.7 m):

- These are distances from the tractor's own track, with no trailer model in them, so the
  antenna's place and the 3.3 m change nothing here.
- **Automatic U-turns** (11): the drill landed 0.74 m off its pass. It was
  within 5 cm after 14.5 m (median), after 21.9 m in 4 turns of 5, and after
  43.9 m at most.
- **Turned by hand, then AutoSteer** (36): the drill landed 0.14 m off. Within
  5 cm after 11.7 m (median), and after 19.2 m in 4 turns of 5.
- So the 20 m the planner starts with fits this drill.
- Tried again with the 16 turns of 14 December (all turned by hand): without
  RTK the two receivers' own errors (4.5 cm, against 1.5 cm with RTK) hide
  the settling. It needs another day with RTK on both.
- After the planner's own U-turns on 15 December (6 turns, also without
  RTK) the drill was within 10 cm after 18.8 m (median): see
  [15 December](#15-december-the-u-turn-planner-still-without-rtk).
- In the automatic turns the tractor turned about 2° less than AutoSteer
  asked (worked out from its path, slip included): about 18° at the median,
  so the real radius was about 8.2 m, not 7.7 m. 5 m before landing the
  tractor was still 32° off the pass (11° when turned by hand): that is why
  the drill landed further off.

### The largest angle

On 3 Dec, manoeuvring with AutoSteer off, the drill stood at 85° to the
tractor; on 5 Dec,
getting out of the mud, 94°. Past 90° the model folded the wrong way while the
real drill did not. **Tool › Hitch › Largest angle to the tractor** stops the
model at the angle where the drawbar touches the tyre: keep it at 0 (no limit)
until that angle is measured on the tractor. Since then a bug report also
carries the implement's log and the largest angle of the job.

### The work sensor

The sensor on the drill, on the board's **WORK** input, reads the arm of the
metering wheel, on the drill's left side. It read "lifted" for short moments
while sowing: on the afternoon of 3 Dec about 19 times a minute, almost all
under 1 s; on 5 Dec mostly in soft ground near where the tractor got stuck;
on 8 Dec over 1,400 short drops in under 3 hours. Each one turned the section
off and left a gap on the map.

On 11 Dec the logs showed why: the more the drill's right side is down, the
more the arm drops out of the sensor's reach ([the table](#the-work-sensor-and-the-drills-tilt)). From 3 to 11 Dec,
2.6 of the 14.5 ha sown (18 %) was left off the map and painted back from the
logs. On 14 Dec it changed 11,408 times in the day, and the app painted only
3.58 of the 5.34 ha sown; on 15 Dec, 12,794 times, about 7.5 short blips
every 100 m with the drill down. On 16 Dec it read "working" on only 11 to
18 % of each run once the drill's right side was 2° or more down, against 71
to 91 % below that. The app does not filter it, so on 23 Dec a second sensor
was fitted beside the first, both on the same **WORK** input: either one that
sees the arm says "working".

**With the two sensors, on 24 Dec, it read "working" all along the passes** up
to 4° of drill roll, right side down, and 96 to 99.5 % of the way from 4 to 7°.
With the drill lifted at the turns it read "lifted".

**On 28 Dec, sowing with the two sensors, it was lost again** when the drill leaned to the
right: 14 % of the time at 3 to 4°, and 20 to 30 % above 4°. The app left 0.14 of the
2.2 ha off the map. In the mud it was also lost with the drill down
([above](#in-the-mud)). The gap from the sensors to the arm, and mud on them, are the next
things to look at.

### The tractor's roll zero

The roll zero matters: 0.4° wrong is 2 cm at a 2.80 m high antenna, on
alternate sides each pass. It can be found from the field, without level
ground: on neighbouring passes driven opposite ways over the same ground, the
roll read one way and the other way, half added together, is the zero's
error. For this tractor that gave about −1.1° on 3 and 5 Dec. The −1.5° set
on a garage floor was 0.4° off: that floor is probably not level.

After the board's box was fixed again on 11 Dec, turning round on one spot
gave −0.71°. The app does this for you: the steer wizard's
[Zero by turning round](/steering/roll-zero/).

A quick check on any flat place: park, read the roll, turn round onto the
same spot. With the right zero the two readings are equal and of opposite
sign; otherwise half their sum is what to add to the zero.

### The log itself

The first day's log showed two gaps, both fixed in the fork: the log stopped
for about a minute each time the RTK corrections dropped, and the pass and
cross-track columns were empty.

## Still open

- **The work sensor**: one sensor lost the metering wheel's arm on most of
  each run once the drill's right side was 2° down (16 Dec). With a second one
  beside it the slope test of 24 Dec had almost none, but on 28 Dec, sowing, it was
  lost again 14 to 30 % of the time from 3° of lean to the right.
- **Internet in the tractor**: the line shift waits for fresh RTK
  corrections, and they were too old for most of the time on 8 and 11 Dec.
  On 14, 15 and 16 Dec none came at all: on 14 and 15 Dec the position was
  about 1.4 m off and the tractor swung about twice as much on its line. On 23
  and 24 Dec the farm's own base with a radio gave both receivers RTK with no
  internet.
- **The line shift just after a U-turn**: for about 25 m it could move the line
  the wrong way (24 Dec). Changed since, but the test of 26 Dec could not tell
  how well it works, and that of 27 Dec measured only the middle of each pass.
- **Curves tighter than 30 m radius with AutoSteer**: the 22.5 m one of 27 Dec has to be
  driven again. The bends of 28 Dec were driven by hand.
- **The tractor to the left of its line**, both ways: 3.3 cm on 28 Dec. Next: Smart WAS
  while sowing, on a long straight pass with good signal.
- **Why the drill pulls 5 cm to the left** on level ground: it is
  [real](#the-drill-pulls-5-cm-to-the-left), but the cause is not known.
- **The line shift off against on with every setting right**: on 28 Dec they all were,
  but the option was on the whole day.
