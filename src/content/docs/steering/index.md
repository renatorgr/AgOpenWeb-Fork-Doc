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

:::note[Next beta]
<!-- next-beta #877 -->

Two faults of the beta of 30 December 2026, and of the official app, put right for the next
beta:

- **AutoSteer switched on in contour or on a recorded path** first turns the wheels to the
  angle of the last time it was on, for up to a second. Switch it on slowly there, with your
  hands on the wheel. In the next beta the wheels start straight.
- **The steer wizard's motor test stopped half way** can leave **Invert Motor** the wrong way
  round, and saved. AutoSteer then turns the wheels away from the line. After a test that was
  stopped, check Invert Motor before you drive.

:::

In the steer wizard's **Antenna Position** step, a box **Distance from
centerline** (+ = right, - = left), in metres, under **Left**, **Center** and
**Right**, sets how far the antenna is from the tractor's centre line.

### Pages in this section
