---
title: Hold the line when RTK is lost
description: When RTK corrections drop, the jump in the position is taken out so the tractor stays on its pass for up to 3 minutes.
sidebar:
  order: 3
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
