---
title: Steering
description: Measure the steering instead of guessing, tune the guidance on a line, balance a steering that answers differently to each side, zero the roll without level ground, hold the line when RTK is lost, and know forwards from reverse at the start with one antenna.
sidebar:
  order: 1
childList: true
---

Setting the AutoSteer gains by hand takes time and a feel for it. This fork
adds tests that **measure** the steering and propose values, and keeps every
value they measure.

Read the official pages first:

- [AutoSteer](https://docs.agopenweb.org/software/setup/autosteer/)
- [Steer Wizard](https://docs.agopenweb.org/software/setup/steer-wizard/)

The tests are **Steering tests** on the [Fork Extras page](/about/fork-extras/)
(switched only with AutoSteer off). Switched off, the wizard has no Tune the
Wheel Response step, and Tune on Line, Bench and Wheel are hidden.

:::caution[The wheels move by themselves]
In these tests the wheels turn with nobody steering. Check that nobody is near
the front wheels, keep your hands near the steering wheel, and know how to stop
the steering before you start.
:::

**The steer wizard's tests stop when the steer module goes quiet** (a cable, the Wi-Fi, its
power) (_Next beta._)<!-- next-beta #915 -->: a second after its last answer, with "The steer
module doesn't answer, so the test stopped." They stop too when the module lets go: the steer
switch, a hand on the wheel or a kickout. In the beta of 1 January 2027 and before, and in the
official release 27.1.1:

- The motor test and **Maximum Steering Angle** can go on. The angle where the wheels happened to
  stand is then saved as the lock. If one of them was interrupted, check **Max Steer Angle**.
- The motor test can go on raising the power with no answer from the module. Stop it yourself.

**AutoSteer does not go on with no position from the receiver** (_Next beta._)<!-- next-beta #905 -->.
The screen says "AutoSteer not available - no position from the receiver". That goes for the
steer switch too: put it off and on again once the position is back. In the beta of 1 January
2027 and before, and in the official release 27.1.1, a steer switch put on without GPS makes
AutoSteer go on by itself when the GPS comes back.

**Check Invert Motor once** if you ever stopped the steer wizard's motor test half way with the
beta of 30 December 2026 or before, or with the official release 26.8.1 or before. It can be
left the wrong way round, and saved: AutoSteer then turns the wheels away from the line. An
update does not put it back.

### Pages in this section
