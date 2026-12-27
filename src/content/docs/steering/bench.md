---
title: Bench test
description: Let the simulator move the real steering, to test a steering motor or valve on the bench, or let the real steering wheel drive the simulated tractor.
sidebar:
  order: 7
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

## Wheel: the real steering drives the simulator

**Wheel**, beside Bench on the simulator bar, is the other way round: the simulated
tractor is steered by the real wheels, at the angle the steer module sends. It is for
showing a steering motor indoors, at a fair for example, with no GPS: turn the steering
wheel and the wheels on the screen turn with it.

![The simulator on the map with the Wheel button green: the tractor's front wheels are turned 12° to the right, the simulator bar reads 12.0°, and the roll gauge on the right reads 2.0](./img/simulator-wheel.jpg)

_A pretend steer module sent the angle and the roll in this picture._

- **On its own**, you steer by hand and the simulated tractor goes where you steer.
- **With Bench on too**, AutoSteer turns the real motor, and the simulated tractor
  follows its line only as well as that motor does.
- **It moves nothing real**: only Bench does. So it does not ask first, and turns
  green.
- The status bar at the top shows two angles beside the heading, over the word **STEER**:
  the one the app asks for, and under it the one the wheels are at. They show whenever a
  steer module answers, not only here. The official app has them too, from the release
  after 26.8.1.
- The roll gauge shows the real IMU's roll. That comes with the GPS receiver's
  messages, so the board needs a receiver plugged in, but no fix. Leave its antenna
  unplugged: a real fix turns the simulator off.
- It shows while the simulator is on and a steer module answers, and does not start
  with **10x** on.
- It is never saved, and goes off by itself when the simulator is turned off, 10x is
  turned on or the module is silent for 2 seconds.
- An installer has tried it on a real AiO board with a Keya motor, no wheel angle sensor
  and the antenna unplugged: the wheels' angle and the IMU's roll both show.
- An installer's idea. The official app has neither button.

Fork Extras: **Steering tests**, for both buttons.
