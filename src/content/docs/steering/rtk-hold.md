---
title: Hold the line when RTK is lost
description: When RTK corrections drop, the jump in the position is taken out so the tractor stays on its pass for up to 3 minutes.
sidebar:
  order: 4
---

Without corrections (no mobile signal in a valley, an NTRIP caster down) the
receiver's position jumps half a metre to two metres sideways. AutoSteer then
pulls the tractor across, off its pass.

With **Configure Vehicle… › GPS › Hold the line when RTK is lost** (on at
first):

- The jump is measured and taken out, so the tractor stays on its pass for up
  to 3 minutes.
- When RTK is back, the line goes back to the true position slowly, with no
  pull on the steering.
- The fix label shows how much is held, for example "GPS Fix, held 0.9 m".

![Vehicle Configuration, GPS tab, all of it: Dual antenna on the left; on the right Single antenna, then RTK with RTK lost alarm, Alarm stops AutoSteer and Hold the line when RTK is lost set to On](./img/vehicle-gps.png)

![Drawing, top view of a tractor on its pass when RTK is lost and the position jumps 1 m sideways. Left, off: AutoSteer pulls the tractor 1 m off its pass. Right, on: the jump is taken out and the tractor stays on its pass, and when RTK is back the line goes back slowly.](./img/extra-rtk-hold.svg)

_Drawing, not to scale: RTK lost on a pass, without and with the hold._

Tried on a tractor with RTK cut on purpose: the tractor stayed on its pass.

:::caution[Only for a few minutes]
The receiver drifts without corrections, and the hold lasts up to 3 minutes.
Watch the line, and get RTK back.
:::

## No satellites at all

With its antenna unplugged, or inside a shed, the receiver sees no satellites, but its
module still sends messages with no position in them.

- AutoSteer goes off within 1 s, and the sections within 2 s.
- The tractor stays on the map where it was.
- The **GPS data lost** box says why: "The receiver sees no satellites. Look at its antenna
  and the sky above it." (_Next beta._)<!-- next-beta #853 -->

:::caution[Up to the beta of 30 December 2026, AutoSteer stays on]
Those betas take the empty message as a real position, at the field's starting point. With
AutoSteer on, the tractor is steered from there, and no alarm comes. The official app does
the same. Take over at once if the tractor jumps on the map, and check that the antenna's
cable is tight before you start.
:::
