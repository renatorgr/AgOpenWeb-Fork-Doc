---
title: Tune the steering
description: The steer wizard's Tune the Wheel Response step, Tune on Line on the AutoSteer page, each side's own Minimum To Move and the left and right balance, the wheel speed, and Smart WAS Calibration.
sidebar:
  order: 2
---

Two tests, in this order:

1. **Tune the Wheel Response** (in the steer wizard) finds how hard the module
   must push the wheels: Minimum To Move, Max Limit and Proportional Gain.
2. **Tune on Line** (on the AutoSteer page) then finds how the guidance should
   steer onto the line: Steer Response, or Aggressiveness and Overshoot
   Reduction.

Nothing changes in your settings until you press **Use these values**.

## Tune the Wheel Response

![The steer wizard's Tune the Wheel Response step: Wheel speed wanted (Gentle, Normal, Fast), Start, and the values it finds: Minimum To Move Right and Left, Max Limit, Proportional Gain, Slow the Faster Side and Wheel speed](./img/steering-wheel-response.png)

A step of the **steer wizard**, after the Ackermann circle. It finds Minimum To
Move, Max Limit and Proportional Gain by moving the wheels and measuring how
they answer.

- Engine at working speed, oil warm, wheels about straight, nobody near the
  front wheels. Best while rolling slowly on open ground.
- It first checks that **the stop works**: it asks you to turn the steering
  wheel by hand, or switch the steer switch off, until the module lets go. With
  no stop at the wheel set up, the only stop is the page's **Stop** button.
- Then the wheels move by themselves for one to two minutes: small moves
  first, then swings of up to 20° from where they started. Wheels that go on
  past 22° stop the test.
- With Max Limit under 50 it does not start, and says why: the module is
  always sent at least 50.
- With a Keya set to go
  [soft near the set point](/modules/wheel-angle/#a-keya-that-shakes-on-the-line) on the
  module's page, set that to **off** first, and put it back after.
- You can leave this step out with **Next**.

It was first run on two tractors, standing still and at walking pace, and the
Max Limit rules come from those runs.

### Each side on its own

Some steering does not turn equally fast to both sides, and a valve can need more
to start one way than the other. It can happen on a tractor with two steering
cylinders too: the user who asked for this has one. The step measures each side
and can set:

- **Minimum To Move Right** and **Minimum To Move Left**, each side its own;
- **Slow the Faster Side (%)**, which slows the faster side down to the other
  one's speed.

They are on the AutoSteer page, under the gains, and can be changed by hand.

An example, on a steering whose left side turns about a quarter faster than the
right: the step finds it, sets **Slow the Faster Side** to left 20 % and checks
that the module takes it. Both sides started to move at PWM 48, so they keep the
same Minimum To Move.

![The Tune the Wheel Response step after a run, before the values are taken: Use these values and Keep the old values, then the result. Minimum To Move 44 to 46 (first movement at PWM 48 to the right, 48 to the left), Max Limit 89 to 89 (about 21°/s), Proportional Gain 14 to 14, Slow the Faster Side 0 to left 20. The left side turns 1.24 times as fast as the other for each PWM above where it starts to move: it is driven at 80 % above its Minimum To Move, so both sides answer alike.](./img/tune-sides-result.png)

After **Use these values** the boxes hold what the step found:

![The same step after Use these values: In use now, Minimum To Move 46, Max Limit 89, Proportional Gain 14, Slow the Faster Side left 20 %, wheel speed 21°/s. The boxes: Minimum To Move Right 46 and Left 46, Max Limit 89, Proportional Gain 14, Slow the Faster Side -20, Wheel speed 21.3.](./img/tune-sides-in-use.png)

_A run in the app on the emulated steer module of its own tests, set up with the
left side 1.25 times as fast as the right. A real steering gives its own
numbers. Both pictures are from before the round (i) below was there._

:::note[Needs this fork's steer module firmware]
The steer module must know these two values: the
[v4.5_AiO_WEB firmware](/modules/steer-module/) of 30 Nov 2026 or newer. With
another firmware they stay at 0, the wizard says so, and the module steers as
before.
:::

**The round (i)** beside each of the three settings opens a line that says which
firmware it needs. Tap it again to close it. The app also asks the steer module's web page
which firmware it has. With another one, or one from before 30 Nov 2026, the three
are grey and locked, here and in the wizard. One **Minimum To Move**, which every
firmware reads, shows above them:

![Part of the AutoSteer page with another firmware on the board: Minimum To Move at 25 can be changed. Under it Minimum To Move Right, Minimum To Move Left and Slow the Faster Side (%) are grey, each with a round blue (i). The last one's is open: Works only with the AiO_WEB firmware (github.com/renatorgr/Boards), 30 Nov 2026 or newer. With any other firmware it does nothing. Locked: the board connected has another firmware, which cannot use it.](./img/sides-locked.png)

_In the simulator. Seen locked on a real board with another firmware. Not tried yet on a real
board with this fork's firmware, where they stay open._

- The values are kept, and can be changed again once the board has the right firmware.
- With no board connected, nothing is locked.
- The lock can take about 20 seconds after the board connects: the app asks the board up to
  three times before it decides. A board that never answers counts as another firmware.
- An installer's idea. The lock and the (i) have no switch.
- **If you write firmware**: yours can unlock them too, by saying that it takes them. See
  [Settings the board's firmware must know](https://github.com/renatorgr/AgOpenWeb/blob/implements-extras/Docs/WEB_CLIENT.md#settings-the-boards-firmware-must-know).

Before it offers them, the step checks that the module takes them, by the PWM
the module reports while it drives each side. Each value is kept or left out
on its own, and the result says which:

- **kept as found** when the check can't tell (too few readings, or a
  difference too small to show): a firmware that does not know them leaves
  them out, which changes nothing;
- **one left out, the other kept**, when the module took only one of them;
- **driven otherwise**, when the module drives with them, but not as the
  firmware they are made for: check which firmware the steer module runs;
- **update the steer module's firmware** only when neither value was taken.

### Wheel speed

**AutoSteer page › Speed › Wheel speed (°/s)** is how fast the steering turns
the wheels. Tune the Wheel Response measures it. The
[warning to slow down before a U-turn](/field/u-turns/#slow-down-before-a-u-turn),
the [stops at hard boundaries](/field/hard-boundaries/#the-implement-heading-across-a-hard-boundary)
and the [simulator](/screen/simulator/#the-tractor-of-the-vehicle-profile) use it. 0 means not measured: a slow
15°/s is taken.

![The AutoSteer page with Full open and the Speed tab chosen: Manual turns, Manual turns speed, Min and Max steer speed, and Wheel speed (°/s) at 0, not measured yet](./img/autosteer-speed.png)

## Tune on Line

**AutoSteer page › Full › Tune on Line**.

![The Tune on the Line panel: status Ready, what to do now, the Try both modes tick (ticked), the Start, Stop, Use these values and Keep old values buttons, and what to do](./img/steering-tune-on-line.png)

1. Drive with AutoSteer on, on a long straight line, at the speed you work at.
   If you work at several speeds, use the fastest: a value found slower can
   swing when you go faster.
2. Press **Start**. You can press it before you are on the line: the first
   value starts by itself once AutoSteer holds the line.
3. For each value tried, the line moves 30 cm to the right and back, and the
   time to get onto it without swinging past is measured.
4. It proposes **Steer Response** (Pure Pursuit), or **Aggressiveness** and
   **Overshoot Reduction** (Stanley), and says the speed they were found at.

Your own values steer again when AutoSteer goes off, a turn comes, or you
press **Stop**. Closing the panel stops the run too, and so does a change to
the dead zones, the tool's offset, width or overlap, or another tool profile
loaded. Measure again when you work faster.

The 30 cm is never kept as the line's own nudge. Up to the beta of 30 December 2026 it is,
when the line is saved, or left for another one, in the middle of a value: the line then opens
30 cm off its passes. Press **Stop** first. (_Next beta._)<!-- next-beta #877 -->

### Try both modes

Tick **Try both modes, Pure Pursuit and Stanley, and suggest the better one**
before **Start**:

- Your own mode is tuned first, then the other one at the same speed, from
  your values for it. It takes about twice as long.
- The panel says which mode it is measuring now (for example "both modes:
  Stanley now"), and at the end which one it chose.
- The better one: first, a value that gets onto the line on both moves (out
  and back) beats one that only came back; then the clearly quicker one; then
  the one that goes less past the line; then the one with fewer swings. About
  the same keeps your own mode.
- **Use these values** sets the chosen mode too, with its values. The other
  mode's settings are left as they were.
- U-turns, the way onto a pass, contour and recorded paths keep steering with
  your own mode while it runs.

Each mode's run is kept in the
[calibration history](/steering/calibration-history/), and the comparison too.

### Colours on the Steer Response slider

A guide for those who find the number hard to read: **AutoSteer
Configuration**'s **Steer Response** (Pure Pursuit) gets a band under its
slider and a legend under the row: red from 1 to 2 (too aggressive), green
from 2 to 3.5 (the values most used) and orange from 3.5 to 10 (too slow).
**Fast** and **Slow** above the slider lose their green and red while the band
shows. A guide only: the value stays yours, nothing is refused or moved.

- **Off at first.** Switch it on in **File / Application Menu › Fork Extras ›
  Steering**.
- The bands come from AgOpenGPS, whose Look Ahead Hold is this same number.
- An installer's idea.

![AutoSteer Configuration on its Pure Pursuit tab: Steer Response 3.0 between Fast and Slow, both in grey; under the slider a band red, then green, then a long orange part, and the legend Too aggressive, Most used, Too slow; Integral 0% below](./img/steer-response-colours.png)

_In day mode, with the extra on._

Fork Extras: **Colours on the Steer Response slider**.

## Smart WAS Calibration

**AutoSteer page › Smart WAS Calibration** learns the wheel angle sensor's zero
from the angle the wheels hold to stay on the line. That angle changes with the
implement's load, so:

- Do it while working as you usually do: the implement in work, at your
  working speed, on long straight passes. AutoSteer on, above 2 km/h, within
  0.5 m of the line.
- A sample counts only where the tractor drives straight for 10 m before it and
  10 m after it, within 5 cm. Curves, U-turns, the way back onto the line and
  Tune on Line's moves are left out. Fixes lost, a jump in the position, or a
  fix the app turns down for its quality or HDOP, or holds after RTK is lost,
  start the 10 m again. When NTRIP drops and the receiver keeps its RTK fix on
  old corrections, the samples still count.
- **Statistics** shows more rows: **With a section on** (the share of the
  samples taken with a section on), **Left out, not straight** (how many
  readings were left out) and **Left out, poor GPS fix** (how many were left
  out for a fix turned down).
- Press **Apply** once the confidence reaches 40 % or more. Apply starts again
  with no samples, so it is offered again only after 200 new ones, taken with
  the new zero.
- Another vehicle or tool profile, or a change to the WAS zero, Counts per
  Degree, Ackermann or Invert WAS, starts it again with no samples.

Each Apply is kept in the
[calibration history](/steering/calibration-history/), with what its samples
were taken in.

### Each implement's own steer angle in work

A no-till drill in work pulls the tractor's rear to one side, so the wheels
need another angle to go straight in work than with the drill lifted. A WAS
zero learned either way leaves the tractor beside its line the other way.

- The WAS zero stays the tractor's own, set with the implement lifted.
- Each tool profile keeps its own **Steer angle in work** (**Configure Tool… ›
  Tool › Switches**, up to 5° either way, 0 adds nothing), added to the
  steering while the work switch says in work. It needs the work switch set in
  the same tab.
- The work switch must say the other thing for 0.5 s first, then the angle
  eases in or out at 1°/s. AutoSteer engaged in work adds it at once.

Smart WAS learns both, telling the samples apart by the work switch:

- Lifted, they give the tractor's WAS zero: the **Statistics** card is then
  called **Tractor (implement lifted)**.
- In work, they give the implement's angle, in a new card **Implement in
  work**: what the work switch says **Now**, **Samples in work**, **Steer angle
  in work**, **Confidence**, **Left out, just lowered or lifted** (the 5 s
  after each change) and **In use** (the angle set and the angle added now).
- Drive some long straight passes lifted and some in work, AutoSteer on, at
  your working speed.
- **Apply** puts in the WAS zero once it reaches 40 % confidence, and the
  implement's angle with it once that reaches 40 % too, into the tool profile
  in use. The angle is never applied alone: it is measured against the samples
  lifted.

Fork Extras: **Each implement's own steer angle in work** (on at first,
switched only with AutoSteer off). Off, one WAS zero serves every implement,
nothing is added in work and Smart WAS takes every reading for the WAS zero.
The setting is hidden, and kept for when it is switched on again.

## The results in the log

The motor test, the maximum steering angle test and Tune the Wheel Response
write what they found to the log as `[Steer wizard]` lines (the PWM that first
moves each side, the wheel speed at each PWM, each gain tried, the locks
reached). So a bug report holds the numbers. Every value is also kept in the
[calibration history](/steering/calibration-history/).
