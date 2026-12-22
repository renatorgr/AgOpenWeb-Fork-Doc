---
title: Where the wheel angle comes from
description: The steer module can take the wheel angle from a WAS, from a Keya motor without a WAS, or from an IMU on the wheel; what each one needs and how to change it.
sidebar:
  order: 4
---

AutoSteer has to know where the front wheels point. The steer module can take
that angle from three places:

|                        | What it needs                                           | After every start                      |
| ---------------------- | ------------------------------------------------------- | -------------------------------------- |
| **WAS** (as always)    | a wheel angle sensor on the axle                        | nothing: it knows at once              |
| **Keya motor, no WAS** | a Keya, and the app's A/D converter on **Differential** | 5 m straight, or a button              |
| **Wheel IMU**          | an IMU on the knuckle and one on the tractor            | a turn of about 90°, then 5 m straight |

Until the angle is known AutoSteer stays off, and the app's screen says what
is missing. The steering wheel works as usual.

## A Keya without a WAS

The motor counts its own turns, but starts from wherever it was when it got its
power. So the module waits until it knows where straight ahead is:

- drive **5 m straight**, faster than 2.5 km/h, or
- put the wheels straight and press **The wheels are straight now** on the
  module page's **Status** tab.

Losing the motor's power forgets it, and the module waits again.

## A wheel IMU

:::caution[New: compare it first]
Tried only with a pretend tractor so far, on every combination of receiver,
motor and IMU. Compare it with the WAS before it steers, then try it slowly in
an open field.
:::

An IMU on the steered wheel's knuckle turns with the tractor and with the
wheel. The tractor's own IMU turns only with the tractor. The difference is
the wheel angle. No sensor arm to bend, no zero to set.

- **On the wheel**: a small
  [board in a box](https://github.com/renatorgr/Boards/tree/main/WheelImu_Board)
  with its own IMU chip, or a TM171 or a BNO085 wired to it, on the CAN bus. It
  lies flat; upside down is fine.
- **On the tractor**: a TM171, BNO085 or LSM6DSK320X, as for the heading.

### Compare it with the WAS

With the WAS still steering, the card **Wheel IMU (test)** shows on the
**Status** tab as soon as the board is heard. Drive a few passes with turns and
look at **Difference**: under about 0.5° driving straight and 1° in turns is
good. **Save the last 5 minutes (CSV)** keeps the numbers.

![The card Wheel IMU (test), ready: the angle in large figures, State ready (test only), WAS now and a difference of a tenth of a degree or so](./img/fw-wheel-imu-test.png)

### Steer by it

1. **Settings › Steering › Wheel angle from: Wheel IMU**, then **Save** and
   **OK**. AutoSteer must be off.
2. Drive a turn of about 90°, then 5 m straight, faster than 3 km/h. The card
   ticks off its four steps:

   ![The card Wheel IMU after a start: node on the CAN bus and tractor's own IMU ticked, drive a turn now, drive straight 5 m still to do; State: wheel IMU: drive a turn of 90 deg or more](./img/fw-wheel-imu-waits.png)

3. The app's screen says **Wheel IMU ready: autosteer can be engaged**. With a
   steer switch, turn it off once first.

The app's WAS settings (zero, counts per degree, Ackermann) are not used then:
**Zero WAS** does nothing. The motor's settings count as always.

### When it stops

AutoSteer goes off at once when the board on the wheel goes silent, an IMU
stops, the angle does not match the GPS, or the wheels do not follow. Drive
straight again to go on.

A box fitted or set wrong never gets ready. The card marks the step that
fails, and the card and the app's screen say why:

![The card Wheel IMU with no IMU on the tractor: a cross at tractor's own IMU, and State: the wheel IMU needs the tractor's own IMU: none found](./img/fw-wheel-imu-fault.png)

| On the screen                                   | What to look at                                           |
| ----------------------------------------------- | --------------------------------------------------------- |
| wheel IMU not on the CAN bus                    | its power, CAN H and L not swapped                        |
| does not see the turns: fit it lying flat       | the box stands on its side                                |
| does not turn with the wheels: on the knuckle?  | the box is on the axle or the frame                       |
| the wheel IMU and the tractor's IMU are swapped | each one in the other's place                             |
| wrong yaw direction set                         | **Settings › Found by itself › Yaw direction**: automatic |
| antennas swapped?                               | the two antenna cables                                    |

Try it without a board: the
[simulator](https://renatorgr.github.io/Boards/teensy/) has **Wheel IMU:
steers instead of the WAS** in its bar. All the details are in the
[firmware's README](https://github.com/renatorgr/Boards/blob/main/Firmware/v4.5_AiO_WEB/README.md#wheel-imu).
