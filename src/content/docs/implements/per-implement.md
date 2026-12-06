---
title: Headland, skip and line per implement
description: Each implement keeps its own headland, U-turn skip and chosen line in each field, and an implement with no headland of its own is offered one in whole passes of its width.
sidebar:
  order: 4
---

In the official app a field has one headland, one U-turn skip choice and one
chosen line, whatever implement you work it with. Work a field with an 8 m
sprayer and then with a 3 m drill, and the drill gets the sprayer's headland:
24 m at the ends is 8 drill passes, and 8 m at the sides is 2 2/3 of them.

In this fork **each implement keeps its own, in each field**:

- the headland,
- the U-turn skip mode and rows,
- the line chosen.

An implement is a tool profile. Load another tool profile with the field open,
or open the field with another one loaded, and that implement's own headland,
skip and line are put in the field. A message says what changed.

## An implement with no headland yet

The first time an implement is used in a field, it keeps the headland in use,
and the app **offers one in whole passes of its width**:

- at the ends: the U-turn's distance from the boundary plus twice the U-turn
  radius, rounded up to whole passes;
- at the sides: one pass.

For a 3 m drill with an 8 m turn radius and 2 m from the boundary, that is
18 m at the ends and 3 m at the sides. Accept it, or keep the one in use and
change it in Field Builder.

![Drawing, top view of a field. Left, off: the 3 m drill gets the 8 m sprayer's headland, 24 m at the ends and 8 m at the sides, which is 8 drill laps at the ends and 2 2/3 at the sides. Right, on: the drill's own headland, offered as 18 m at the ends and 3 m at the sides, whole laps of the drill.](./img/extra-per-implement.svg)

_Drawing, not to scale: the same field with the sprayer's headland and with the drill's own._

The offer is made when the headland in use is one piece along the passes, or
one round the whole boundary. A headland drawn edge by edge is kept as it is.

## Things to know

- **The lines are the field's**, for every implement. Only which one is chosen
  is the implement's. Each implement counts the passes in its own width.
- **AutoSteer on: the line never changes.** A tool profile loaded with
  AutoSteer on keeps the line in use, and it becomes that implement's.
- A tool profile renamed or saved under another name counts as another
  implement.
- A line saved before this fork kept each line's pass width opens on its own
  pass, with no made-up nudge: its place is read in the width it was counted
  in, the implement in use or another tool profile whose passes it is whole
  of (_Next beta._)<!-- next-beta #576 -->.
- The field's own files hold the implement in use, so AgOpenGPS and AgShare
  read one headland, as before. The copies for each implement are in
  `PerImplement.json` beside them.
- The skip choice is the field's only with
  [U-turn skip kept per field](/field/u-turns/#u-turn-skip-kept-per-field) on.

Switched off on the [Fork Extras page](/about/fork-extras/) (**Headland, U-turn
skip and line kept per implement**), the field has one of each, as in the
official app.
