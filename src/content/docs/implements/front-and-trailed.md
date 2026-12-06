---
title: Front and trailed implements
description: A front implement kept on the line round bends, U-turns planned for where a front or trailed implement goes, the green path drawn for the implement, and an S onto a line beside a hard fence.
sidebar:
  order: 4
---

AutoSteer steers the tractor's rear axle onto the line. An implement on the
rear 3-point linkage follows it closely. A front implement and a trailed one
do not, and this page is about them.

:::caution[Mostly tried in the simulator]
The front implement round bends and the S beside a fence have been used in the
field with an 8 m front boom. The rest has been tried in the simulator only.
:::

## A front implement round bends

An implement ahead of the tractor runs outside the line on every bend: an
implement 4.5 m ahead runs 0.2 m out on a 50 m bend, 0.5 m on a 20 m bend and
1.3 m on an 8 m bend. That leaves gaps on the inside and overlaps on the
outside.

With a **Front Fixed** tool, this fork steers the tractor a little inside
each bend, so the implement runs on the line, never tighter than the tractor
can turn. Once the tractor is on the line (within 1 m and 20°), the wheels
are set for the bend where the tractor is, so the implement also stays on the
line where a bend starts and ends.

In the simulator, an 8 m front boom 4.9 m ahead went from 9 cm to 2 cm off at
the start and end of a 20 m bend.

![Drawing, top view of a tractor with a front boom on a bend of the line. Left, the official way: the tractor is on the line and the middle of the boom runs outside it. Right, this fork: the tractor runs a little inside, and the boom runs on the line.](./img/extra-front-bends.svg)

_Drawing: a sprayer (8 m front boom 5 m ahead, tank behind) to scale, round an 11 m bend. The boom runs 1.1 m outside the line._

Fork Extras: **A front implement round bends** (switched only with AutoSteer
off).

## An S onto a line beside a hard fence

When AutoSteer is turned on, or the line is moved or changed, with the tractor
off the new line and the implement near a **hard** boundary, AutoSteer drives
a smooth S onto the line that keeps the implement's ends inside the fence.

- A front implement swings out ahead of the tractor as it straightens, so its
  S is longer: about 60 m for an 8 m front boom 4.5 m ahead, moving one pass at
  8 km/h; about 20 m for a rear implement.
- The S is drawn on the map.
- When no S fits, AutoSteer goes off with the alarm and says to move over by
  hand.

![Drawing, top view of a tractor with a front boom moving onto a new line beside a hard fence. Left, the official way: a short S, and the boom swings out over the fence as the tractor straightens. Right, this fork: a longer S that keeps both ends of the boom inside the fence.](./img/extra-s-fence.svg)

_Drawing: a sprayer (8 m front boom, tank behind) to scale, onto a line 8 m over. The S is drawn shorter than it is in the field._

Fork Extras: **An S onto a line beside a hard fence** (switched only with
AutoSteer off).

## The green path

The green path of a U-turn, and of the way onto a pass, is drawn where the
implement goes, not where the tractor's rear axle goes:

- with a front implement, where its middle goes: an 8 m boom 4.7 m ahead on a
  5.4 m turn swings 1.8 m further out than the tractor;
- with a trailed implement (a drill, a trailed sprayer, a tool behind a tank),
  where its working line goes: it cuts inside the tractor's turn.

Only the drawing changes. The turn itself follows the setting below.

With Fork Extras › **Map drawings** off, the green path is drawn for the
tractor, as the official app does (_Next beta._)<!-- next-beta #577 -->.

## U-turns planned for the implement

**Configure Tool… › U-Turn › U-turns planned for.** The choices depend on the
tool type. **The tractor** is the official way and the default.

### With a front implement

- **The tractor**: the turn is the tractor's path at the U-turn radius. The
  implement swings outside it, past the turn line and past the next pass,
  before it comes onto the next pass.
- **The front implement**: the turn is the path of the implement's middle,
  which stays inside the turn line and goes from one pass onto the next. The
  tractor follows behind it, never tighter than the U-turn radius, and starts
  to turn sooner. The implement comes square to the next pass over about three
  times its distance ahead of the rear axle.

![Drawing, top view of a U-turn with a front boom. Left, planned for the tractor: the boom's middle swings past the turn line and past the next pass. Right, planned for the front implement: the boom's middle stays inside the turn line, and the tractor follows, turning sooner.](./img/extra-uturn-front.svg)

_Drawing: a sprayer (8 m front boom, tank behind) to scale, passes 16 m apart, U-turn radius 6 m. The blue line is the tractor, the green dashes the middle of the boom._

A manual U-turn and the way to the start of a pass are planned the same way.
Where such a turn does not fit, and for a K-turn, the turn is planned for the
tractor, so there is never no turn where there was one.

### With a trailed implement

A trailed implement cuts inside the turn and comes onto the next pass well
after the tractor: a drill with its wheels 4 m behind the pin, about 17 m past
the top of the turn.

- **The tractor**: as in the official app.
- **Implement: wide exit**: the tractor goes about 2 m past the next pass and
  comes back onto it, as a driver does with a trailer. The implement is then
  on the pass and square to it when the tractor is (that drill: 7 to 9 m past
  the top of the turn).
- **Implement: whole turn**: the same, and where the passes are far enough
  apart (that 3 m drill: two passes skipped or more), the tractor turns on a
  wider arc, so the implement's working centre turns at the U-turn radius:
  less steering lock for the tractor, a wider circle for the implement. The
  turn leaves the pass about 1 m earlier.

![Drawing, top view of a U-turn with a trailed drill. Left, planned for the tractor: the drill cuts inside the turn and comes onto the next pass about 17 m after the top. Right, Implement: wide exit: the tractor goes about 2 m past the next pass and comes back, and the drill is on the pass 7 to 9 m after the top.](./img/extra-uturn-trailed.svg)

_Drawing, not to scale: the blue line is the tractor, the green dashes the drill's working line._

Where the wider turn does not fit, the next simpler one is used, down to the
tractor's turn.

These choices are part of **The U-turn tab's extras** on the
[Fork Extras page](/about/fork-extras/).

## The drawbar's largest angle

**Configure Tool… › Tool › Hitch › Largest angle to the tractor (°)**, for a
trailing tool: the angle at which the drawbar touches a rear tyre. The map
holds the implement there, as the tyre pushes it round, instead of drawing it
turned further than it can go. 0 means no limit.

![Tool Configuration, Hitch tab for a trailing tool: Trailing hitch, Largest angle to the tractor and Implement length](./img/tool-hitch.png)
