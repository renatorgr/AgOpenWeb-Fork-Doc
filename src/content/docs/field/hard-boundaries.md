---
title: AutoSteer and hard boundaries
description: The safety stops this fork adds - AutoSteer off before the implement crosses a hard fence or obstacle, no line outside a hard boundary, laps through a narrow part, and AutoSteer that no longer flickers on and off.
sidebar:
  order: 4
---

A **hard** boundary is a fence, a wall or a bank the implement must never
cross. These stops are safety, so they have **no switch** on the Fork Extras
page: they are always on in this fork.

:::caution[You are still the driver]
These stops switch AutoSteer off and sound the alarm. They do not brake. Stay
in the seat and take over when the alarm sounds.
:::

## The end of a pass with no U-turn

At the end of a pass where no U-turn is made (no pass with room at this end,
no turn that fits, or U-turns off), AutoSteer goes off with the alarm **a
metre into the headland**. That leaves the headland to turn by hand. The
official app steers on.

- This also works on a pass bent round obstacles in the headland.
- A U-turn planned for one end is dropped when the tractor turns round on the
  pass, so the stop still works at the other end.
- With a [way through the headland](/field/u-turns/#dead-end-no-u-turn-fits)
  set to Ask or Drive, the way is offered first.

## The implement heading across a hard boundary

With no U-turn planned, when an end of the implement is heading out across a
hard boundary (AutoSteer joining a line from a corner, for example), AutoSteer
goes off with the alarm.

- It looks along the curve the tractor is steering, so on a boundary curve it
  does not go off at a bend with the tractor on the line.
- The whole implement is looked at, so a tip of the fence narrower than the implement stops
  AutoSteer too. Up to the beta of 30 December 2026 only its two ends are, and such a tip can
  come in under its middle. (_Next beta._)<!-- next-beta #877 -->
- It looks a metre ahead at least, however slowly the tractor creeps. Up to the beta of
  30 December 2026, under 1.8 km/h, a front boom can be driven out over the fence with
  AutoSteer on. (_Next beta._)<!-- next-beta #885 -->
- The look starts from the angle the wheels are really at, measured from the
  tractor's own positions, and turns them towards the angle the line asks for
  at the [wheel speed](/steering/tuning/#wheel-speed) (15°/s when it is not
  measured). Before, it took the wheels as already there: joining a line with
  the wheels still turned the other way, an 8 m front boom went 1.4 m over the
  fence in the simulator with AutoSteer on.
- The same is done for a hard obstacle ahead of the implement, and for an
  implement already inside one while off the line.
- In a U-turn too, an implement already inside a hard obstacle takes AutoSteer
  off. The implement is looked at every 0.25 m, and a trailed one is followed
  along the curve as it is pulled.
- A U-turn planned ahead cuts the look short at the turn's start only when the
  tractor will drive on into that turn: within 1.5 m of its way in and 45° of
  its heading, with the start ahead. With the official app's
  [U-turn planner](/field/u-turns/#the-official-apps-u-turn-planner), a turn
  driven wide can leave the tractor several metres off the next pass, or
  facing back, with the next turn already planned. The fence and hard
  obstacle checks then look the whole way, so AutoSteer still goes off before
  the implement crosses.
- While a U-turn is driven with AutoSteer on, an implement more than 0.5 m
  further over a hard boundary than it was when the turn started takes
  AutoSteer off with the alarm: "AutoSteer off: the U-turn is taking the
  implement over the hard boundary. Steer by hand." Before, the fence check was off in a turn, so a turn
  driven wider than its path (wheels slower than it asks) could take an 8 m
  boom more than 2 m over the fence. It is measured at a point every 0.25 m
  across the implement, and starts again when AutoSteer comes back on, the
  boundary changes or the implement's width or offset changes. When the
  implement's place can't be read, it goes off too: "AutoSteer off: the
  implement's place against the hard boundary can't be read in this U-turn.
  Steer by hand."
- With AutoSteer on, at any moment (in a U-turn, on a line, reversing), the
  tractor more than 0.3 m inside an obstacle not set to Drive through, hard,
  low or soft, takes AutoSteer off with the alarm: "AutoSteer off: the tractor
  is in Inner 2. Steer by hand." (with that obstacle's number). The tractor's
  pivot is looked at. Before, nothing watched the tractor in a soft obstacle:
  a U-turn driven too fast for the steering could be lost, and the line then
  took the tractor back onto the next pass across a soft Go around obstacle.
  In the simulator the tractor went up to 3.2 m in without this, and stops 0.3
  to 0.4 m in with it. When the tractor's place against the obstacle can't be
  read, it goes off too.

## No line outside a hard boundary

- A pass that lies wholly outside a hard boundary (a lap of a boundary curve
  outside the fence, say) is not shown when the tractor is outside the field
  with AutoSteer off: the nearest pass inside is shown.
- Moving the line onto such a pass is refused with a message.

## Moving onto a line beside a hard fence

AutoSteer drives an S onto the new line that keeps the implement inside the
fence, or goes off when none fits. See
[An S onto a line beside a hard fence](/implements/front-and-trailed/#an-s-onto-a-line-beside-a-hard-fence).

## Boundary curve laps

- **Through a narrow part.** On a closed boundary curve, an inner lap that
  can't keep its distance from the fence where the field narrows is no longer
  joined straight across along the fence. That stretch isn't drawn, and
  AutoSteer goes off with the alarm 10 m plus 2 s before it.
- **At the seam.** Where a closed boundary curve starts and ends, an inner lap
  now goes straight on through the seam, instead of running 20 cm past it and
  back.
- **In the corners.** The laps go into the field's corners, as in AgOpenGPS. They were
  rounded to the U-turn radius, which left about 3 m of a square corner out with an 8 m
  radius. The tractor can't turn that sharply: stop in the corner and back into it to
  work it. This comes from the official app.

## AutoSteer flickering on and off

With the steer switch set to Button, the app sometimes took AutoSteer off just
as it went on, and the steer module's answer turned it on again, on and off
for seconds with the alarm. The app now ignores the module's "steering" for
1 s after it takes AutoSteer off itself.

## A module heard twice

A computer on the tractor's network by cable **and** on its Wi-Fi hears every
module twice. The app now says so ("Connected to the modules twice") and uses
one link only, until the other is disconnected.
