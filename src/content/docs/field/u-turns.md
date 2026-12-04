---
title: U-turns
description: The U-turn tab's extra settings (headland gaps, joining a line at the start of the pass, a way through the headland at a dead end, teardrop turns, turns near the crop), skip worked passes, the skip kept per field, and a warning to slow down.
sidebar:
  order: 3
---

The official [U-turns](https://docs.agopenweb.org/software/u-turns/) page
explains how U-turns work. This page lists what this fork adds. The new
settings are on **Configure Tool… › U-Turn**, so they go with the implement.

Together they are **The U-turn tab's extras** on the
[Fork Extras page](/about/fork-extras/). Switched off (only with AutoSteer
off), the U-turn tab has only the official settings, and the fork's are kept
for later.

:::caution[Simulator first]
Most of these have been driven many times in the simulator on real field
shapes, and some on a tractor. Stay in the seat and watch each new kind of
turn the first time.
:::

## The U-turn tab's extra settings

![Configure Tool, U-Turn tab: the official settings at the top, then this fork's Drive across a headland gap, Joining a new line in the headland, Dead end, U-turns planned for, Teardrop U-turn at obstacles, U-turns near the crop and Going around obstacles](./img/tool-uturn.png)

### Drive across a headland gap up to

Where a pass leaves the turn area and comes back within this distance across
the headland only (a narrow tip of the field, a notch in its edge), it is
driven on with the sections off, and the turn is planned beyond. 0 turns at
the first crossing, as in the official app.

### Joining a new line in the headland

What AutoSteer does when it is turned on, or the line is moved or changed,
with the tractor in the headland facing the field:

- **Nearest point**: steer to the nearest point of the line, as AgOpenGPS.
- **Ask**: steer to the nearest point, and offer the way to the start of the
  pass, with a sound and two buttons.
- **Start of the pass**: drive through the headland to where the pass begins,
  when the way fits.

The way stays in the headland at the U-turn radius, keeps the implement the
distance from a hard boundary and out of obstacles. When it does not fit, the
nearest point is used. **Straight before the headland line** is how far
before the crop the tractor is straight on the pass (a front implement's reach
is added).

With the tractor facing out of the field, **Ask** and **Start of the pass**
turn it round through the headland when there is room.

### Dead end: no U-turn fits

When no U-turn fits at the end of a pass, a way forward only is looked for:
on along the pass out of the crop, through the headland, and onto the start of
a pass still to do nearby.

- **Off**: AutoSteer goes off at the end of the pass, as in the official app.
- **Ask**: the way is drawn dashed, with two buttons, until the end of the
  pass. Not taken, AutoSteer goes off at the end of the pass.
- **Drive without asking**.

The way keeps the implement off the crop still to do, the distance from a hard
boundary, and out of obstacles, at the U-turn radius. It may cross passes
already worked. When nothing else fits, it can drive back along a worked pass
to its far end, and turn there onto a pass still to do.

### U-turns planned for

The tractor, or the front or trailed implement. See
[Front and trailed implements](/implements/front-and-trailed/#u-turns-planned-for-the-implement).

### Teardrop U-turn at obstacles

Where an obstacle stops the pass and the next pass is the one beside it, the
turn first loops the other way, into the free room beside the obstacle,
crosses its own pass behind and comes onto the next one.

- It reaches only one turn radius past where it leaves the pass, so less of
  both passes is left before the obstacle.
- It is made only where it leaves less to do than the usual turn, with the
  same checks as every turn.

### U-turns near the crop

Only with a headland and the sections off in it (**Tool › Sections › Off in
headland**). As the headland is not worked on the passes, the U-turn at the
field's edge is made as near the crop as the implement allows, not at the turn
line.

- The implement is off the crop before it leaves the pass, keeps off it through
  the turn, and is straight on the next pass before it comes onto the crop
  again.
- Where it does not fit, the turn is made at the turn line as before.
- Not at obstacles.

### Going around obstacles

The curve radius and safety margin of the
[Go around](/field/obstacles/#going-round) bends.

## Skip worked passes

The **Ignore worked tracks** skip mode works differently:

- A pass counts as done by what is painted on the map, not by a section having
  been on somewhere on it. Where a bay cuts the passes, doing the short piece
  no longer marks the whole pass done.
- A pass more than half done but left short of the end the tractor is at
  counts as still to do there.
- When the next pass in the order is more than four passes over, the turn goes
  onto the nearest pass still to do instead, and the order starts again from
  there.
- With the headland on and its sections off, a pass that lies only in the
  headland is left to the headland laps.
- **The number of rows skipped counts in this mode too**: with 3 rows the turn
  goes four passes over, and the passes left are done on the way back.

## U-turn skip kept per field

The skip mode (Normal, Alternative, Ignore worked tracks) and the number of
rows are saved with each field, and come back when it opens, also after
AgOpenWeb was closed. A field never changed opens in Normal.

Switched off (Fork Extras: **U-turn skip kept per field**), the choice is kept
until AgOpenWeb closes, and the next field opened gets the last one used. With
[per implement](/implements/per-implement/) on, each implement keeps its own.

## Slow down before a U-turn

A sound, and the speed to slow down to, when the steering would take the
U-turn ahead too wide at this speed. It uses how fast the steering turns the
wheels, which the steer wizard measures: see
[Wheel speed](/steering/tuning/#wheel-speed). Not measured, a slow 15°/s is
taken.

Fork Extras: **Slow down before a U-turn**. The turn is steered the same
either way.

## A manual U-turn beside a hard fence

With the implement already nearer a hard boundary than the U-turn distance (a
pass along the fence), the manual U-turn button did nothing, even to turn away
from the fence. Now the turn is made as long as the implement stays inside the
boundary.
