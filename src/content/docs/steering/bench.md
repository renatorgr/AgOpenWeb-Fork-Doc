---
title: Bench test
description: Let the simulator move the real steering, to test a steering motor or valve on the bench.
sidebar:
  order: 5
---

The official app keeps the simulator away from the real steering. For a bench
test (a steering motor on the desk, a valve on a test rig) this fork adds a
**Bench** button to the simulator bar.

- It shows while a steer module answers.
- It asks first, then turns red. With it on, AutoSteer on the simulator makes
  the steer module turn the real wheels or motor.
- It is never saved, and goes off by itself when the simulator is turned off or
  the module stops answering.

:::danger[Never on a tractor with the engine running]
With Bench on, the steering moves while the simulated tractor drives. Use it on
the bench only.
:::
