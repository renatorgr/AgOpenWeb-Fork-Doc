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

:::note[The planner makes the U-turns]
As in the official app, the
[search planner](/field/u-turns/#the-official-apps-u-turn-planner) makes the
U-turns, on at first. Its turns do not use this fork's headland gap, dead end
way, U-turns planned for, teardrop or U-turns near the crop: the U-turn tab
hides them while the planner runs, with the turn style and Smoothing.
**Joining a new line in the headland** works with both and stays. To use the
others, switch off Fork Extras: **U-turns by the search planner**; it changes
at the next start.
:::

:::caution[Simulator first]
Most of these have been driven many times in the simulator on real field
shapes, and some on a tractor. Stay in the seat and watch each new kind of
turn the first time.
:::

## The U-turn tab's extra settings

![Configure Tool, U-Turn tab: the official settings at the top, then this fork's Drive across a headland gap, Joining a new line in the headland, Dead end, U-turns planned for, Teardrop U-turn at obstacles, U-turns near the crop and Going around obstacles. Each of this fork's settings has an orange question mark in a ring beside its name; the one of Dead end is pressed and its note shows under the setting. Under them the official hints, among them the speed a turn of this radius is comfortable up to](./img/tool-uturn.png)

Each of this fork's settings on the tab has an orange **?** beside its name:
tap it to show or hide a short note on what the setting does. The notes start
folded, so the tab scrolls less.

_The tab with the planner off, so it shows every setting of this fork._

### Drive across a headland gap up to

Where a pass leaves the turn area and comes back within this distance across
the headland only (a narrow tip of the field, a notch in its edge), it is
driven on with the sections off, and the turn is planned beyond. 0 turns at
the first crossing, as in the official app.

![Drawing, top view of a field with a notch in its edge. Left, gap 0: the pass meets the headland round the notch and the U-turn is made there, leaving the rest of the pass. Right, a gap wider than the notch: the pass is driven on across the headland and goes on.](./img/extra-headland-gap.svg)

_Drawing, not to scale: a pass that crosses the headland round a notch in the field edge._

### Joining a new line in the headland

What AutoSteer does when it is turned on, or the line is moved or changed,
with the tractor in the headland facing the field:

- **Nearest point**: steer to the nearest point of the line, as the official
  app does.
- **Ask**: steer to the nearest point, and offer the way to the start of the
  pass, with a sound and two buttons.
- **Start of the pass**: drive through the headland to where the pass begins,
  when the way fits.

The way stays in the headland at the U-turn radius, keeps the implement the
distance from a hard boundary and out of obstacles. When it does not fit, the
nearest point is used. **Straight before the headland line** is how far
before the crop the tractor is straight on the pass (a front implement's reach
is added).

![Drawing, top view of a tractor in the headland facing the field, and a new line. Left, Nearest point: the tractor steers for the line and is still turning when it comes onto the crop. Right, Start of the pass: a way at the U-turn radius in the headland, straight before the crop.](./img/extra-join-line.svg)

_Drawing, not to scale: joining a new line from the headland._

With the tractor facing out of the field, **Ask** and **Start of the pass**
turn it round through the headland when there is room.

If an obstacle, the fence or the headland is changed while the way is driven, and the rest of
it no longer fits, a new way is looked for, and you are told when there is none. If the tractor
then faces a hard fence, AutoSteer goes off.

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

![Drawing, top view of a pass ending at a hard fence where no U-turn fits. Left, the official way: AutoSteer goes off at the end of the pass. Right, Ask or Drive: a way through the headland onto a pass still to do, drawn dashed.](./img/extra-dead-end.svg)

_Drawing, not to scale: a dead end at a hard fence, and the way forward._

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

![Drawing, top view of an obstacle across two passes. Left, the usual U-turn leaves the pass early and comes onto the next one further back. Right, the teardrop loops into the free room beside the obstacle, crosses its own pass, and leaves less of both passes undone.](./img/extra-teardrop.svg)

_Drawing, not to scale: the usual U-turn and the teardrop at an obstacle; the hatched parts are left before the obstacle._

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

![Drawing, top view of the end of a pass with a headland. Left, the official way: the U-turn reaches the turn line near the boundary. Right, U-turns near the crop: the U-turn is made just beyond the edge of the crop.](./img/extra-uturn-near-crop.svg)

_Drawing, not to scale: U-turns at the turn line and near the crop, with the headland worked later._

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
- AutoSteer turned on in the headland goes to the nearest pass still to do
  that the way through the headland reaches straight, and says so ("AutoSteer
  joins pass 3R, the nearest one still to do"). Moving the line a pass, or
  another track, is your own choice and is left alone. Fork Extras: **The
  U-turn tab's extras**.
- Lined up on a pass still to do that lies only in the headland band along a
  fence, AutoSteer keeps that pass and goes off 20 m before the fence. Before,
  it sent the tractor to a pass further over.
- Lined up on the pass shown, AutoSteer turned on in the headland keeps that
  pass, worked or not, when the tractor is within a pass width of its line,
  heading within 45° of it, with the crop ahead within 150 m. Before, when no
  way in fitted the turning radius, it sent the tractor 1 to 6 passes over.

## U-turn skip kept per field

The skip mode (Normal, Alternative, Ignore worked tracks) and the number of
rows are saved with each field, and come back when it opens, also after
AgOpenWeb was closed. A field never changed opens in Normal.

Switched off (Fork Extras: **U-turn skip kept per field**), the choice is kept
until AgOpenWeb closes, and the next field opened gets the last one used. With
[per implement](/implements/per-implement/) on, each implement keeps its own.

## The first U-turn's side

- The first automatic U-turn on a line, from a pass with room on both sides,
  goes to the side whose next pass is still to do at that end, as the painted
  map shows. Before, it always turned away from the AB line, even onto a pass
  already worked. With no map, or both sides alike, it still turns away
  from the AB line.
- The side picked with the U-turn arrow is kept when AutoSteer goes off (a
  pressure kickout as you press the arrow, say), for a turn not started yet.
- The arrow or the number of rows changed while the next turn is still being worked out: it is
  worked out again for the new choice (_Next beta._)<!-- next-beta #906 -->. In the beta of 1 January 2027 and
  before, the turn for the old choice can still be driven. Look at the turn on the map.

## U-turns switched off in the middle of a turn

The U-turn button switches off the automatic U-turns only. AutoSteer stays on.

- **In a U-turn being driven**, that turn is finished onto the next pass, and no
  other is made. The screen says "Automatic U-turns off: this U-turn is
  finished, and no other is made". A manual U-turn is finished too.
- **A U-turn only planned**, not started yet, is dropped, as before.

The official app does the same from the version after 26.8.1; only the message
on the screen is this fork's.

## No U-turn tighter than the tractor steers

AutoSteer never steers past **Max Steer Angle**, so the tightest turn the
tractor makes is its wheelbase over the tangent of that angle: a 2.7 m
wheelbase at 23° turns no tighter than 6.4 m.

- A **U-turn radius** set tighter than that is refused, for an automatic or a
  manual U-turn: no U-turn is planned, the sound of a U-turn that can't be
  made plays once, and the message says which radius to set, for example "No
  U-turn: the U-turn radius of 4.3 m is tighter than AutoSteer steers this
  tractor (…). Set the U-turn radius to 6.4 m or more - take over manually".
- Before, such a turn was planned anyway: the wheels stayed at the maximum
  angle and the tractor ran wide of the turn.
- Change the U-turn radius, the Max Steer Angle or the wheelbase, and the
  U-turn is planned again.
- The planner's U-turns, automatic or by hand, keep to this limit too. Up to the beta of
  30 December 2026 they do not.
- [Go around](/field/obstacles/#going-round) bends already keep to the same
  limit.

## The tractor runs wide of a U-turn

Too fast for its wheels, a tractor can leave the U-turn's path. More than 4 m off it,
AutoSteer goes off with the alarm, and the screen says "AutoSteer off: the tractor is more
than 4 m off the U-turn. Finish the turn by hand, and take the next one slower."

- Finish the turn by hand, line up on a pass and switch AutoSteer on again there.
- Before, the app took the turn as done and left AutoSteer on: it steered to the next pass
  from 20 to 35 m away, and across it. That was seen on a round field in the simulator, at
  15 km/h where the app asked for 8. The official app still steers on.
- It is always on: it has no switch in Fork Extras.

## Slow down before a U-turn

A sound, and the speed to slow down to, when the steering would take the
U-turn ahead too wide at this speed. It uses how fast the steering turns the
wheels, which the steer wizard measures: see
[Wheel speed](/steering/tuning/#wheel-speed). Not measured, a slow 15°/s is
taken.

It comes at every end of a pass, also where an obstacle cuts the pass in
pieces and there is a U-turn before each one. The betas up to 27 December 2026 give
it only at the first of those ends.

Fork Extras: **Slow down before a U-turn**. The turn is steered the same
either way.

The official app now has its own notice, kept beside this one: with the
approach alarm, a tractor more than 1 km/h over the speed a turn of the U-turn
radius is comfortable at gets "Slow to 11 km/h for the turn." That speed is
shown under the radius in the U-Turn settings (11 km/h at a 6 m radius). It is
about how the turn feels in the cab; this fork's warning is about whether the
steering keeps up.

When both are due for the same U-turn, one message shows: this fork's, with its sound and
the lower of the two speeds. Up to the beta of 30 December 2026 both may show.

## A manual U-turn beside a hard fence

With the implement already nearer a hard boundary than the U-turn distance (a
pass along the fence), the manual U-turn button did nothing, even to turn away
from the fence. Now the turn is made as long as the implement stays inside the
boundary.

## The official app's U-turn planner

The official app's search planner makes the automatic and manual U-turns in
place of the method before it. In this fork it is Fork Extras: **U-turns by
the search planner**, and it changes the next time AgOpenWeb starts.

- **On at first**, as the official app now plans with it for everyone.
- On, the U-turn tab shows its **Max Turn Length** and hides what only the
  method before it reads (see above). There the Extension is called
  **Settling distance**: the straight run the implement needs on the next
  pass to be back on the line after a turn. For a trailed seed drill the
  logs say 20 m fits: see
  [Back on the pass after a turn](/implements/implement-gps-results/#back-on-the-pass-after-a-turn).
- With automatic U-turns on, the planner drives round an obstacle on the pass
  itself, [Go around](/field/obstacles/#going-round) or not, so the pass is not
  bent round it. With U-turns off, and on a boundary curve's laps, it still is.
- That holds at the very end of each of the planner's turns too: the next
  pass is no longer bent there, the tractor no longer follows such a bend past
  the planner's next turn, and **No room to go around … on this pass** no
  longer shows at every turn's end. Beside a
  hard obstacle, AutoSteer also stays on there between one way round and the next.
- **A wide turn**, onto a pass more than twice the U-turn radius away, runs along the
  turn line: a bend out of the pass, the turn line, and a bend into the next pass. Up to
  the beta of 30 December 2026 it can go straight across from pass to pass. This comes from
  the official app.
- **The way round an obstacle** can swing far off it. The official app's newest planner
  runs it along the obstacle's own outline. In this fork that is off for now: on a
  simulated field with ten obstacles, some jobs then stopped half way.
- **Change a setting, and the U-turn ahead is planned again**: the U-turn radius, the
  distance from the boundary, the implement or the fence. Up to the beta of 30 December 2026
  the turn already planned is still driven, as it was before the change.
- **Steering by hand, with U-turns on**, the turn at the end ahead is on the map too,
  with the next pass, the distance to it and the alarm before it. It is only shown:
  the tractor takes it when AutoSteer is on before the turn starts. This comes from the
  official app.
- **A trailed implement round a bend**, beside a hard fence or an obstacle: the
  pass goes on where the implement fits as it is really pulled, and ends before
  the bend where it does not. The betas up to 27 December 2026 take it as straight
  behind the tractor. With them a pass 2 m from a hard fence can end before the bend,
  and AutoSteer then drives onto the next pass with the implement down. On the
  inside of a bend the implement can go over the fence, up to 1.5 m on the app's
  test curves.
- Two AutoSteer guards (an obstacle ahead with no turn before it, and a line
  joined in the headland that runs out of the field) go by the planner's
  answer: they take AutoSteer off only where the planner has no turn, or when
  it has not answered after a short wait (a second's driving, 1 m at least). With U-turns off both work as
  before.
- Off, the method before the planner makes the U-turns, with its turn style,
  Smoothing and this fork's U-turn settings.
