---
title: Obstacles
description: A choice per obstacle (U-turn before it, Go around, Drive through), low obstacles a boom can pass over, trees added as circles, obstacles drawn on the map, and several deleted at once.
sidebar:
  order: 2
---

In the official app an obstacle (an inner boundary) is hard or soft, and the
tractor turns before a hard one. This fork adds a choice for each obstacle,
a third level for ditches, and tools to draw many obstacles quickly.

All of this is **Go around, low obstacles and the obstacle tools** on the
[Fork Extras page](/about/fork-extras/). Switched off (only with AutoSteer
off), an obstacle chosen as Go around gets a U-turn before it and a low one is
hard, as the official app reads the field. The choices stay in the field.

## What to do at each obstacle

In the **boundary list**, each obstacle has its own choice:

![The boundary list with three tree circles: Inner 1 set to Go around, Inner 2 to U-turn, Inner 3 to Drive through, and the + Circles, + Polygon, Move, Round all and Size all tools](./img/obstacles-list.png)

- **U-turn before it**: the pass ends at the obstacle, as in the official app.
- **Go around**: the pass bends round the obstacle and goes on.
- **Drive through**: the obstacle is ignored for guidance.

![Drawing, top view. Left, the official way: the pass ends at the tree with a U-turn, and the rest of the pass is left for later. Right, this fork with Go around: the pass bends round the tree and goes on.](./img/extra-go-around.svg)

_Drawing, not to scale: U-turn before a tree (the official way) and Go around._

Tap a column title to give every obstacle that choice, or tap an obstacle on
the map to find its row.

:::caution[Go around is still being tested]
Go around has been driven in the simulator on real field shapes, and only
little on a tractor. Watch every bend with your hands on the wheel.
:::

### Going round

![The map with the same three trees: the guidance line bends round the Go around tree (blue) on the pass ahead; the U-turn tree is yellow and the Drive through tree is a dashed circle](./img/obstacles-go-around-map.jpg)

_The pass bends round the blue Go around tree. The yellow tree gets a U-turn before it, and the dashed one is driven through._

The settings are on **Configure Tool… › U-Turn › Going around obstacles**:

- **Curve radius**: the tightest the pass bends round the obstacle. Smaller
  starts and ends the curve nearer the obstacle.
- **Safety margin**: the room kept between the implement and the obstacle,
  0.3 m at least.

When the tractor is too fast for a bend ahead, a sound plays and the speed to
slow down to is shown (Fork Extras: **Slow down before a Go around bend**).

With the official app's [U-turn planner](/field/u-turns/#the-official-apps-u-turn-planner)
and automatic U-turns on, the planner drives round an obstacle on the pass
itself, so the pass is not bent round it. The bend is still used with U-turns
off and on a boundary curve's laps.

The side the tractor goes round an obstacle is chosen for each pass on its
own, once the obstacle is behind the tractor.

Backing away from a Go around obstacle in front no longer takes AutoSteer off.
(_Next beta._)<!-- next-beta #885 -->

**A fence corner in the way**: where a corner or a spike of a
hard fence comes over a pass, and the implement does not fit past it, the pass
goes round it in the same way and the rest of the pass is worked. Before, the
pass ended there with a U-turn. This is for a corner up to 60 m long with 20 m
of the pass clear before and after it; with no room to go round, the pass ends
there as before.

## Hard, low or soft

Tap an obstacle's level in the list to go **Hard → Low → Soft**.

### Low obstacles: a boom over a ditch

**Low** is for a ditch or anything else a high implement can pass over but the
tractor's wheels can't. It is drawn with brown dashes.

Whether the implement passes over is the **implement's** choice, set once in
its tool profile, never per field or per job (a setting changed in the field
is easily forgotten, and the drill ends up in the ditch):

- **Configure Tool… › Tool › Type › Passes over low obstacles**: only for a
  front or rear fixed implement high above the ground, such as a sprayer's
  boom. Off at first, and never for a trailed one.
- With it on, the implement goes over the obstacles marked Low in every field,
  while that tool profile is loaded. A message says so.
- **The tractor's wheels always keep out**, at the U-turn's distance from the
  boundary, as at the fence. Hard obstacles stay hard.

![Tool Configuration, Type tab for a front sprayer boom: Front Fixed chosen, the front sprayer picture, then Sprayer Tank…, and at the end Low obstacles (ditches) with Passes over low obstacles and what it does when on](./img/tool-type-front.png)

In the simulator, an 8 m front boom with this on sprayed up to the ditch's edge,
with the sections off over the ditch, where before it stopped 1.6 m short.

![Drawing, top view of a front boom coming to a ditch marked Low. Left, the setting off: the boom stops short of the ditch and a strip is left unsprayed. Right, the setting on: the boom reaches over the ditch with its sections off there, and the tractor stays out.](./img/extra-low-obstacle.svg)

_Drawing: a sprayer (8 m front boom, tank behind) to scale, at a ditch marked Low._

## The obstacle tools

All in the boundary list:

- **+ Circles**: tap the centre of each tree on the map. Tap **+ Circles**
  again to stop. **Circle size** sets the diameter of new circles.
- **+ Polygon**: tap the corners of an obstacle, and double-tap the last one to
  close it. Drawing goes on with the next obstacle until **Finish** with no
  corners tapped, or **Cancel**. Only the part inside the field is kept.
- **Round all**: makes every obstacle up to 10 m across round (the smallest
  circle that holds it). Long, thin ones and bigger ones keep their shape.
- **Size all**: gives every circle up to 10 m across the diameter in the box.
- **Delete ticked**: tick obstacles in the list (the box in front of each, or
  the one in the title for all). They are outlined red on the map and deleted
  together, with one question. The outer boundary is never deleted this way.

**Round all**, **Size all** and **Delete ticked** ask first, and can't be
undone.
