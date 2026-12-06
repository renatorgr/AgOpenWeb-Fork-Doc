---
title: The simulator
description: The simulator's 10x runs time ten times faster, so a field is worked in a tenth of the time with the same U-turns and sections; a Bench button for bench tests.
sidebar:
  order: 5
---

The official [Simulator](https://docs.agopenweb.org/software/simulator/) page
explains how to drive it. This fork changes two things.

## 10x is a time-lapse

In the official app, **10x** drives the simulated tractor ten times faster
(100 to 250 km/h), and the U-turns are not made.

In this fork, 10x **runs time ten times faster at the speed shown**. Guidance,
U-turns and sections work as at 1x, so a field is worked in a tenth of the
time. The simulator bar shows "10× time". The job's pace, and the time left
worked out from it, are counted as at 1x.

Fork Extras: **The simulator's 10x is a time-lapse** (switched only with the
10x off).

## The tractor of the vehicle profile

:::note[Next beta]
<!-- next-beta #573 #575 -->

Not in the beta of 5 December 2026: it comes with the next one.
:::

The official simulator turns as a 2 m tractor with very fast wheels (180°/s),
whatever the vehicle profile, so it turns tighter than the real tractor.

In this fork the simulator drives the tractor of the vehicle profile:

- it turns with the profile's **wheelbase**;
- its wheels move at the measured
  [Wheel speed](/steering/tuning/#wheel-speed) (a slow 15°/s when not
  measured);
- its position comes from the **antenna**, as a real receiver's does.

The map's front wheels and the steer bar show the wheels as they are turned;
the simulator bar keeps the angle asked.

## Bench

![The simulator bar: SIM, GPS, RST, the steering slider, the speed with its arrows, Stop, 10x and the reverse button](./img/simulator-bar.png)

_The simulator bar with no steer module answering, so without the Bench button._

While a steer module answers, the simulator bar has a **Bench** button that
lets the simulator move the real steering, for a bench test. See [Bench test](/steering/bench/).

## The SIM button

The map's SIM button shows only while the simulator is on. See
[The screen](/screen/screen-extras/#the-sim-button).
