---
title: Calibration history
description: Every value a calibration measures is kept, for each vehicle, and goes into a bug report.
sidebar:
  order: 6
---

A calibration that is run again overwrites the setting. To compare runs, or to
go back to an older value, this fork **keeps every value each calibration
measures**, even the ones the app does not use yet.

## What is kept

For each vehicle profile, one line per run:

- the roll zero and the WAS zero; the roll zero of **Zero Roll** and **Zero
  Now** too;
- the motor test's ramp;
- the maximum steering angle (both locks, where it started, whether it was
  still turning);
- the CPD and Ackermann circles (the diameter, the angle held, the measures
  used, the value before);
- Tune the Wheel Response and Tune on Line, each value tried and what was
  found;
- Smart WAS's Apply, and what its samples were taken in: the share with a
  section on, the mean speed, the samples left out and the tool profile;
- the implement's own steer angle in work that Smart WAS applies, with its
  samples in work and the angle before;
- the implement's
  [roll zero by turning round](/implements/implement-gps/#zero-the-roll-without-level-ground),
  each way, and its **Zero roll (on level ground)**
  (_Next beta._)<!-- next-beta #784 -->;
- the tractor's [roll zero by turning round](/steering/roll-zero/), each way.

A run stopped part way keeps what it had measured.

## Where it is

- In the data folder, `Calibrations/<vehicle profile>.jsonl`. The app never
  deletes it. A vehicle profile renamed takes its history with it, and one
  deleted and made again finds its history.
- In a bug report, `calibrations.txt` lists the newest 100 values, newest
  first.
