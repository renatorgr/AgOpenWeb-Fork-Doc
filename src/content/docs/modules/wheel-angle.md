---
title: Where the wheel angle comes from
description: The steer module can take the wheel angle from a WAS, from a Keya motor without a WAS, from an IMU on the wheel, or from a tractor sold ready for autosteer; what each one needs and how to change it.
sidebar:
  order: 4
---

AutoSteer has to know where the front wheels point. The steer module can take
that angle from four places:

|                            | What it needs                                                 | After every start                      |
| -------------------------- | ------------------------------------------------------------- | -------------------------------------- |
| **WAS** (as always)        | a wheel angle sensor on the axle                              | nothing: it knows at once              |
| **Keya motor, no WAS**     | a Keya, and the app's A/D converter on **Differential**       | 5 m straight, or a button              |
| **Wheel IMU**              | an IMU on the knuckle and one on the tractor                  | a turn of about 90°, then 5 m straight |
| **Tractor's own steering** | a tractor sold ready for autosteer, its brand in **Settings** | nothing: the tractor sends its angle   |

Until the angle is known AutoSteer stays off, and the app's screen says what
is missing. The steering wheel works as usual.

**With one antenna, start off forwards if you can.** The module takes the
first movement for forward. If the tractor backs out of the shed first, a Keya
without a WAS or a wheel IMU has to be driven about 50 m forward above 5 km/h
first (the way to the field), and then as in the table. The module page's
**Messages** then say _Forward and reverse turned round_. With two antennas it
knows from the start. The app has its own way to know:
[Forwards or reverse at the start](/steering/start-direction/).

With one antenna, once the tractor has driven off about 100 m forwards, backing up a
long way no longer turns forward and reverse round. This needs the module's firmware of
31 December 2026 or newer.

## A Keya without a WAS

The motor counts its own turns, but starts from wherever it was when it got its
power. So the module waits until it knows where straight ahead is:

- drive **5 m straight**, faster than 2.5 km/h, or
- put the wheels straight and press **The wheels are straight now** on the
  module page's **Status** tab.

Losing the motor's power forgets it, and the module waits again. With the module's
firmware of 31 December 2026 or newer, so does a loss of less than half a second (a loose
plug). Older firmware did not notice one that short, and could go on with a wrong angle.

### A Keya that shakes on the line

With a WAS or without one. A Keya turns at the speed it is told, so the app's
**Minimum To Move** is a speed too: however small the error, the wheel turns at least
that fast, goes past the angle asked for and comes back.

**Settings › Steering › Keya: soft near the set point** brings that speed in little by
little: nothing at the angle asked for, all of it from the error you choose on.

![The row Keya: soft near the set point in Settings, on off, with its text: For a Keya that shakes on the line: its Min To Move comes in little by little over this error. Default off. Set it to off before AgOpenWeb's steer wizard measures the wheels](./img/fw-keya-soft.png)

- The choices are **off**, as it comes, **0.5° (soft)**, **1°**, **2°** and **3° (very
  soft)**. Start with 0.5° and go up only while the wheel still shakes. Too soft, and
  the wheels can stop a little short of the angle asked for.
- **Set it to off before the steer wizard's
  [Tune the Wheel Response](/steering/tuning/#tune-the-wheel-response)**, and put it back
  after. With it on, the wizard would find a Minimum To Move that is too low.
- The row shows once a Keya was heard. If it does not, update the module's firmware:
  the row came late on 28 December 2026. With a valve, or a motor on a Cytron or an
  IBT2, the choice does nothing.
- **Tried only on a computer, not with a real Keya yet.**

## A wheel IMU

:::caution[New: compare it first]
Tried only with a pretend tractor so far, on every combination of receiver,
motor and IMU. Compare it with the WAS before it steers, then try it slowly in
an open field.
:::

An IMU on the steered wheel's knuckle turns with the tractor and with the
wheel. The tractor's own IMU turns only with the tractor. The difference is
the wheel angle. No sensor arm to bend, no zero to set.

The idea is from MarekJarczewwski's wheel angle sensor with two IMUs for AgOpenGPS, and from
its version in NikName227's
[AOG_v4_Firmware_WebConfig](https://github.com/NikName227/AOG_v4_Firmware_WebConfig). No code
was taken. See [Credits and licences](/about/credits/#the-modules-programs-and-boards).

- **On the wheel**: a small
  [board in a box](https://github.com/renatorgr/Boards/tree/main/WheelImu_Board)
  with its own IMU chip, or a TM171 or a BNO085 wired to it, on the CAN bus. It
  lies flat; upside down is fine. Or a TM171 with no box,
  [wired straight to the steer module](#a-tm171-with-no-box-on-the-radio-port).
- **On the tractor**: a TM171, BNO085 or LSM6DSK320X, as for the heading.

### A TM171 with no box, on the radio port

:::caution[Not tried yet]
Not tried on a real board or on a tractor yet. It needs the module's firmware of 28
December 2026 or later.
:::

A TM171 on the knuckle can be wired straight to the Teensy, on the port of the
correction radio (**Serial3**). It is one or the other: the radio comes out of its
socket, and the corrections have to come from the app (NTRIP).

| Wire of the TM171 | Where                                             |
| ----------------- | ------------------------------------------------- |
| TX                | the Teensy's pin 15 (RX3), the one the radio used |
| GND               | GND of the board                                  |
| Supply            | 5 V, as the tractor's TM171                       |

1. **Before the TX goes on the pin**, power the TM171 alone and measure from TX to
   GND. It must read about 3.3 V: that is the most a Teensy's pin takes.
2. Set it up before it goes on the wheel, plugged in place of the tractor's TM171 or
   by its USB cable. Its settings are the same, better at 100 Hz. On the radio port
   it is only read.
3. On the module's page: **Settings › Radio port (Serial3) › Wired there: wheel's
   TM171**, then **Save**, with AutoSteer off. It counts at once, without a restart.

From there on it is the same as with the box: [compare it with the
WAS](#compare-it-with-the-was) first, then [steer by it](#steer-by-it). The card's first step then says
**TM171 on the radio port**.

![The top of the card Wheel IMU: TM171 on the radio port and tractor's own IMU ticked, drive a turn now, drive straight 5 m still to do; State: wheel IMU: drive a turn of 90 deg or more](./img/fw-wheel-imu-port.png)

- A wire this long beside a motor is less sure than the CAN bus. Use a shielded one,
  away from the motor's wires. What arrives damaged is thrown away and counted on the
  card, as **bad frames**.
- A broken wire switches AutoSteer off within 0.2 s.
- A box on the CAN bus at the same time is not used, and **Messages** says so.
- With the port still on **correction radio**, **Messages** says that a TM171 sends
  there, and nothing steers by it.
- On an implement's GPS the port is always the radio's.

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

| On the screen                                   | What to look at                               |
| ----------------------------------------------- | --------------------------------------------- |
| wheel IMU not on the CAN bus                    | its power, CAN H and L not swapped            |
| no yaw from the wheel's TM171                   | on the radio port: its wire or its power      |
| no yaw (a radio on its port?)                   | the radio is still in its socket              |
| does not see the turns: fit it lying flat       | the box stands on its side                    |
| does not turn with the wheels: on the knuckle?  | the box is on the axle or the frame           |
| the wheel IMU and the tractor's IMU are swapped | each one in the other's place                 |
| wrong yaw direction set                         | **Settings › IMU › Yaw direction**: automatic |
| antennas swapped?                               | the two antenna cables                        |

Try it without a board: the
[simulator](https://renatorgr.github.io/Boards/teensy/) has **Wheel IMU:
steers instead of the WAS** in its bar, and **a TM171 on the radio port, steers**. All the details are in the
[firmware's README](https://github.com/renatorgr/Boards/blob/main/Firmware/v4.5_AiO_WEB/README.md#wheel-imu).

## A tractor sold ready for autosteer

:::caution[New: not tried on a tractor yet]
The module can steer such a tractor through its CAN bus, but it has not been
tried on a real tractor yet. Try it standing first, with nobody near the
wheels, then slowly in an open field, a hand near the wheel.
:::

A tractor sold ready for autosteer has its own steering controller on its CAN
bus. The module steers it through that bus: no WAS, no valve, no Keya. The
tractor measures the wheel angle itself. The messages are those of the
AgOpenGPS CANBUS firmware, for the brands the AiO v4.5 can steer with its one
CAN port:

| Brand                                | Engaged by                                                    |
| ------------------------------------ | ------------------------------------------------------------- |
| Claas                                | the tractor's button, or the app's screen                     |
| Valtra / Massey Ferguson / McCormick | the tractor's button, or the screen                           |
| Case IH / New Holland                | the tractor's button, or the screen                           |
| Fendt (SCR, S4, Gen6), Fendt One     | the screen only: its button is on another CAN bus (the K-Bus) |
| JCB, Lindner                         | the tractor's button, or the screen                           |
| Cat MT, late and early               | the tractor's button, or the screen                           |

**Off by default**: with no brand chosen nothing is sent on that bus.

### Before buying or wiring anything: the unlock and the plug

Some newer tractors let another make's guidance steer them only after their
maker's unlock, and each model has its own plug. Ask the dealer about the
tractor's exact model and year. What is known:

| Tractor                                                                                           | Unlock                                                                                                                                            | Steering CAN bus (V-Bus)                                                                                                                 |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Fendt (SCR, S4, Gen6, One)                                                                        | Fendt's part ACP0595080, steering by others (1)                                                                                                   | not known here                                                                                                                           |
| Claas Arion / Axion, MR models (Axion A44, A50, A51, A60, A61, A64; Arion A74 to A77, A94 to A97) | parameter 64007 of its steering controller (a Danfoss PVED-CL) changed from 27 to 30, saved, its power off and on; only tried on an Axion A60 (1) | not known here                                                                                                                           |
| Claas, before those (Arion A34 to A37, Axion A23, A40, A41)                                       | not known here                                                                                                                                    | at the ATP module, and the steer rocker switch has to power the controller (1)                                                           |
| Case IH                                                                                           | not known here                                                                                                                                    | diagnostic plug behind the seat: pin H CAN H, pin J CAN L; or the guidance controller's 40-pin plug X-716: pin 3 CAN H, pin 13 CAN L (2) |
| Massey Ferguson 6718S, Valtra S4                                                                  | none was needed on the forum's Massey 6718S (4)                                                                                                   | the diagnostic plug labelled X184: pin C CAN H, pin D CAN L (4)                                                                          |
| JCB Fastrac 4220                                                                                  | not known here                                                                                                                                    | the Deutsch diagnostic plug labelled DS3 (4)                                                                                             |
| New Holland, the newest generation                                                                | a code that seems to be for that tractor on that day only; no way round it known (3)                                                              | not known here                                                                                                                           |
| Deutz-Fahr (not in the list of brands)                                                            | not known here                                                                                                                                    | another plug in another place on nearly every model: three kinds on three tractors of 2022 to 2025 (3)                                   |
| The other brands                                                                                  | not known here                                                                                                                                    | not known here                                                                                                                           |

(1) The notes in the AgOpenGPS CANBUS firmware. For the Claas parameter they
warn: it changes the tractor's own safety checks, the driver has to keep the
steering switched off when it is not in use, and the variable-ratio steering
most likely stops working. The module's firmware does not change it.
(2) [MechanicTony/AOG_CAN_Teensy4.1](https://github.com/MechanicTony/AOG_CAN_Teensy4.1).
(3) An installer's experience. A tractor that stays locked can still have a
Keya motor or a valve of its own.
(4) The AgOpenGPS forum:
[Massey 6718S](https://discourse.agopengps.com/t/steering-a-22-mf-6718s-over-canbus/11955),
[Valtra S4](https://discourse.agopengps.com/t/canbus-for-beginners-super-simple/3814?page=59),
[Fastrac](https://discourse.agopengps.com/t/canbus-for-beginners-super-simple/3814?page=41).

**None of it has been checked on a tractor with this board: measure the pins
before connecting.** The CAN tab says so too while the brand chosen is not
heard or not ready.

### Find the plug

On most tractors the steering bus is on pins **C** (CAN H) and **D** (CAN L) of
a round 9-pin diagnostic plug (3). Two things go wrong, also on tractors
straight from the factory (3):

- **The plugs are in each other's place.** Often two or three look the same, so
  where a plug sits does not prove which one it is.
- **Pins C and D are swapped inside the plug.** The board then hears nothing at
  all, as if it were not connected.

To check a plug, leave the brand on **none**, so that nothing is sent. Connect
the board with the ignition on and open the module page's
[CAN tab](/modules/steer-module-page/#can):

| The CAN tab                      | What it means                                          |
| -------------------------------- | ------------------------------------------------------ |
| names the steering controller    | the right plug                                         |
| frames, but no controller        | another bus: try the next plug                         |
| **Nothing heard on the CAN bus** | swap CAN H and CAN L; still nothing: try the next plug |

Only on a bus of 250 kbit/s, the speed the board uses: on another speed it
disturbs what is there (Fendt One's K-Bus has 500).

### Set it up

1. Wire the tractor's steering CAN bus (the V-Bus above) to the AiO: AmpSeal 16 CAN H, 17 CAN L,
   and ground. The board needs its CAN chip (U17, with D5). Never a bus of
   another speed than 250 kbit/s. Take any other guidance system off that bus.
2. Turn the ignition and the tractor's own autosteer switch on. The module
   page's [CAN tab](/modules/steer-module-page/#can) names the brand it hears.
3. Once the CAN tab has heard the bus, **Settings › Steering › Tractor's own
   steering**: choose the brand, then **Save**. It is taken at once and kept through restarts; it is refused while
   AutoSteer is on. The CAN tab then says _ready_, and its angle follows the
   wheels.
4. In the app: Steer Switch on **Button**, Proportional Gain 15, Max Limit 254,
   Min To Move 5 (that firmware's own advice), and **Zero WAS** with the wheels
   straight, which asks before it changes anything. Set the Counts per Degree until the angle on the screen is the
   wheels' own, as with a WAS.

Even with a brand chosen, the module sends nothing until it hears something on
the bus, and stops again after 2 s without a frame. On swapped wires it would
only disturb the tractor's own controllers.

The app's motor settings and Invert WAS are not used. With a Keya on the bus
the Keya steers, and nothing is sent to the tractor. With the Steer Switch on
None or Switch, the tractor's button only turns AutoSteer off.

### When it stops

AutoSteer goes off, and the app's screen and the CAN tab say why:

| On the screen, after **Autosteer off:**     | What to look at                                                                                                       |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| tractor's steering not heard on the CAN bus | nothing from it for 1 s: the ignition, CAN H and L not swapped, the plug, the brand, the maker's unlock (table above) |
| another brand's steering is on the CAN bus  | the brand chosen; the CAN tab names the one heard                                                                     |
| tractor's steering not ready: switched on?  | the tractor's own autosteer switch, its seat and road-mode locks, the maker's unlock                                  |
| the tractor switched its steering off       | the same, while it steered: the driver turned the wheel, or a fault of the tractor                                    |
| the tractor's steer button                  | pressed                                                                                                               |
| the tractor's wheels did not follow         | 5° or more from the command for 3 s: the tractor's steering valve, oil, its fuse                                      |
| another guidance system steers on the bus   | another display or steer module still connected                                                                       |
| a Keya answered: it steers, not the tractor | set the brand to none, or take the Keya off the bus                                                                   |

Try it without a tractor: the
[simulator](https://renatorgr.github.io/Boards/teensy/) has **the tractor's
own (CAN bus)** under Steering in its bar. All the details are in the
[firmware's README](https://github.com/renatorgr/Boards/blob/main/Firmware/v4.5_AiO_WEB/README.md#a-tractors-own-steering).
A tractor that is not in the list: record its bus on the
[CAN tab](/modules/steer-module-page/#record-its-can-bus).
