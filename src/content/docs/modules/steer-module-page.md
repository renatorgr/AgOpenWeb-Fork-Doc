---
title: The steer module's page
description: The web page of the v4.5_AiO_WEB steer module, tab by tab, with pictures, what the module finds by itself, and what is left to choose.
sidebar:
  order: 3
---

The steer module has its own web page. Open it in a browser on the tractor's
network: `http://aio.local/` or `http://192.168.5.126/`.

**Try it without a board:** the
[simulator](https://renatorgr.github.io/Boards/teensy/) is this same page with
a pretend module behind it. The pictures here come from it. Its bar at the top
chooses the receiver, the IMU and the motor; the real page has no such bar.

:::tip[The ? button]
On the Status, IMU, Machine, CAN and Firmware tabs, a **?** in a green ring
opens the card's long note. Tap it again to close it. Settings and GPS have
their short texts always in view. The **Guide** button in the top bar, beside
the moon, opens this page at the section of the tab in view.
:::

## What it finds by itself

Nothing has to be set up on this page before the first drive. The module
finds:

| It finds                                     | How                                  |
| -------------------------------------------- | ------------------------------------ |
| The GPS receiver, its speed and its firmware | asks it at start-up                  |
| One antenna or two                           | the receiver sends a heading, or not |
| The IMU: TM171, BNO085 or LSM6DSK320X        | listens at start-up                  |
| Which way the IMU turns                      | the first turns, against the GPS     |
| AgOpenWeb or AgOpenGPS                       | their hello, at 1 Hz                 |
| A XIAO or a second F9P on the GPS2 port      | listens to the port                  |
| A Keya motor, a wheel IMU node               | the first message on the CAN bus     |

What it cannot know is set in the app, not here: the motor's driver and
direction, the WAS's zero and counts per degree, the switch, the wheelbase
and the antennas' position. AgOpenWeb's steer wizard goes through them.

### Tabs and cards that wait

A tab or a card shows once it has something to show or to set, and then it
stays until the next start: a part that goes silent is a fault to look at,
never hidden.

| Tab or card                                                  | Shows                                                                                                                                                                                                                                                                   |
| ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **CAN** tab                                                  | with the first frame heard on the CAN bus, or with a tractor's own steering or the wheel IMU chosen in Settings (not when it is on the radio port). Never on an implement's GPS. While wiring: the **CAN tab** link in **Settings › Steering › Tractor's own steering** |
| **IMU** tab                                                  | with a TM171 or an LSM6DSK320X, the IMUs with something to set there. Status shows any IMU                                                                                                                                                                              |
| **Machine** tab                                              | with a machine module heard on the network                                                                                                                                                                                                                              |
| XIAO card (Status)                                           | from the XIAO's first hello. **Settings › GPS2 port** says what to check when a XIAO is fitted and nothing is found                                                                                                                                                     |
| Dual-antenna heading (Status and Settings)                   | with two antennas                                                                                                                                                                                                                                                       |
| **Keya: soft near the set point** (Settings)                 | once a Keya was heard, or while it is on                                                                                                                                                                                                                                |
| The radio's rows, the Keya's **Angle from the GPS** (Status) | once the radio has received something, never with the wheel's TM171 on its port; with a Keya                                                                                                                                                                            |

## Status

![The Status tab in its light theme: cards for GNSS, Steering, Dual-antenna heading, IMU, Connections, RTCM corrections and the XIAO, each with its values, green where all is well](./img/fw-tab-status.png)

Everything at a glance. A red or orange box at the top says what is wrong and
what to look at; no box means nothing is. The first card to read when
AutoSteer does not come on is **Steering**: **Last turned off** has the
reason.

With no answer from the module, the Status and Machine tabs go pale: what they show is the last
answer, not the tractor now. Firmware from before 2 January 2027 leaves them as they were.

## Messages

What the module noticed since it started, only when something changes: a
receiver found, corrections arriving, AutoSteer off and why. The last 60 are
kept.

## Settings

![The Settings tab: the cards Operating mode, Dual-antenna heading, IMU, GPS2 port, Radio port, Autosteer safety, Steering, Module role and Board LEDs, each choice with a short text under its name; Save and Restore defaults; and the notes about this installation](./img/fw-tab-settings.png)

| Card                 | What it is for                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Operating mode       | Which program the module talks to. **Automatic** finds it from its hello. **Simulator** is only for tests: no GPS goes to the program.                                                                                                                                                                                                                                                                                                                                                                                                               |
| Dual-antenna heading | Only with two antennas. Take a float heading or only a fixed one, and how long a position waits for its heading.                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| IMU                  | An IMU turned 90° on the board, and the way it turns. **Automatic** learns it in the first turns.                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| GPS2 port            | What was found there: a XIAO or a second F9P, and what to check when a XIAO is fitted and nothing is found.                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| Radio port           | What is wired to the port of the correction radio: the radio, or [a TM171 on the steered wheel](/modules/wheel-angle/#a-tm171-with-no-box-on-the-radio-port). With the TM171 no radio is read there, and the corrections come from the app. Not tried on a real board yet.                                                                                                                                                                                                                                                                           |
| Autosteer safety     | **Check the WAS sensor**: a voltage outside 0.2–4.8 V switches AutoSteer off; the wheel always steers by hand. Off only on a bench without a WAS. **Watchdog**: restarts the module if its program stops for 2 s, with the steering output off.                                                                                                                                                                                                                                                                                                      |
| Steering             | Where the [wheel angle comes from](/modules/wheel-angle/); **Tractor's own steering**, for a [tractor sold ready for autosteer](/modules/wheel-angle/#a-tractor-sold-ready-for-autosteer) (none by default); the speeds AutoSteer works between; a **soft start**; for a [Keya that shakes on the line](/modules/wheel-angle/#a-keya-that-shakes-on-the-line), **soft near the set point**; the **kickout delay**, so a short peak of pressure or current does not stop AutoSteer; and the **steering loop**, 40 Hz or, once it steers well, 100 Hz. |
| Module role          | On the tractor, or on an [implement](/modules/steer-module/#implement-role-a-gps-on-an-implement).                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Board LEDs           | What the three LEDs mean: as the AiO 26, or as the AiO v4.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

**Notes about this installation**, at the bottom, are your own words, kept in
the module through firmware updates.

**Save** applies everything at once, without a restart (the module role and
the watchdog wait for one). **Restore defaults** goes back to the factory
choices.

It sends only what you changed on the page. Firmware from before 2 January 2027 sends every
setting, so a page left open on a phone puts its old values back over what you changed
elsewhere. Reload the page there before you save.

## GPS

![The GPS tab with a UM982: the receiver and its firmware, the receiver check with What the Teensy needs all good and AgOpenGPS settings 26 of 26, then position, dual-antenna heading and constellations with Read from the receiver and Write to the receiver, and a command box](./img/fw-tab-gps.png)

- **Receiver check** compares the receiver with what the module needs. When
  something is missing, a button loads the AgOpenGPS settings.
- **While the receiver is being set up, AutoSteer stays off**: no position comes then. The app's
  screen says "GPS receiver being set up: autosteer waits". When it is done, switch AutoSteer
  on again (a steer switch: off, then on). Firmware from before 2 January 2027 lets it go on,
  and the tractor steers with no position.
- The cards below read and change the receiver's own settings, for those who
  need it.
- A u-blox receiver can also get
  [new firmware](/modules/steer-module/#new-receiver-firmware-over-the-network)
  here.

## IMU

![The IMU tab with a TM171: its type and status, the calibration card with quality 4 of 5, Calibrate gyro and New install calibration, its setup, and the Start direction test, off, with a Switch on button](./img/fw-tab-imu.png)

With a TM171: its calibration and settings. Park the tractor and switch AutoSteer
off first: the buttons are greyed out otherwise. With an LSM6DSK320X the tab has
only the test below.

### Start direction test

A test, off until you press **Switch on**. It looks at whether the IMU's
accelerometer can tell if the tractor drove off **forwards or in reverse**. It
only measures: it steers nothing and sends nothing to the app.

![The Start direction test card switched on, after four pretend starts: Test on, ready: drive off; IMU data at 25 Hz; Starts measured 4, along the IMU's forward axis 3, against it 1, can't tell 0; Against the antennas all 4 the same way as the antennas; the last start's numbers; and the Switch off button](./img/fw-start-direction.png)

_In the simulator, with pretend starts._

- It needs a TM171 with its RX wired to the Teensy (pin 20), or an
  LSM6DSK320X. A BNO085 does not send what it needs, so the card does not show.
- Stand still for 3 s, then drive off, forwards or in reverse. Each start is
  counted, and written in **Messages**.
- With **two antennas** the card compares each start with their answer. **All
  the same way**, or all the other way round (the IMU sits the other way): it
  works on that tractor. A mix: it does not.
- On a TM171 it switches on the raw data for this session only. Nothing is
  saved in the TM171.

It has not been tried on a real tractor yet. What the app does today with one
antenna is on
[Forwards or reverse at the start](/steering/start-direction/).

## Machine

![The Machine tab: the module at 192.168.5.123 sending, and its 19 sections as green squares, all open](./img/fw-tab-machine.png)

Once a machine module is heard: what the sprayer or seed drill module
reports, as the steer module hears it. Only to look at.

## CAN

![The CAN tab with a pretend Claas chosen in Settings: Tractor's own steering, Claas: steering, with the steering controller heard and ready, the wheel angle measured and commanded, the tractor's steer button and the commands sent; CAN bus traffic, frames at 70 Hz; the CAN monitor's table with each identifier, its name, rate and last bytes; and, folded at the end, Tractor not on the list?](./img/fw-tab-can.png)

Shows what the module hears on its CAN bus (250 kbit/s, AmpSeal 16 CAN H and
17 CAN L), once it hears something or a tractor's own steering or the wheel
IMU is chosen in Settings. The module sends only to a Keya, or to the tractor whose brand is
chosen in Settings, and to the tractor only once it hears something on the bus.

- **Tractor's own steering**: with no brand chosen, it names the steering
  controller of a tractor sold ready for autosteer when it hears one, and the
  brand to choose in Settings. With a brand chosen: ready, steering or blocked
  and why, the wheel angle measured and commanded, the tractor's steer button
  and the commands sent. See
  [A tractor sold ready for autosteer](/modules/wheel-angle/#a-tractor-sold-ready-for-autosteer):
  not tried on a real tractor yet. **Nothing heard on the CAN bus** in this
  card: not one frame since start-up, and what to try: the ignition, CAN H and
  CAN L swapped, the next plug
  ([Find the plug](/modules/wheel-angle/#find-the-plug)).
- **CAN bus**: the rate of the frames in Hz, how many identifiers, the Keya, the wheel IMU
  node.
- **CAN monitor**: every identifier heard (up to 64), how often and its last
  bytes. **Pause**, a filter, and **Save the table (CSV)**.
- **Tractor not on the list?**, folded at the end: a recording of the bus.

### Record its CAN bus

Only for a tractor sold ready for autosteer that is not in the list of brands,
or whose steer button does nothing here. The file it saves is what it takes to
add that tractor.

1. Set the tractor's brand to **none** in Settings: then the module only
   listens and sends nothing on the bus.
2. Open **Record its CAN bus** and write the tractor in the box: make, model,
   year and what steers it now.
3. Press **Record**. The page says what to do, in 6 timed steps (100 s in
   all): wheels straight, full left, full right, back to straight, the
   tractor's own autosteer button 3 times, and, if another guidance system is
   on the tractor, a slow drive with it engaged.
4. **Next step** goes on before the time is up. **Stop and save** ends it.

The file is a CSV that opens in SavvyCAN; from its version 243 on, the steps
show there as markers and the tractor's description in the notes. Keep people
away from the wheels.

![Record its CAN bus while recording: the tractor's description greyed out, "Turn the steering wheel slowly to full left and hold it there.", the Next step and Stop and save buttons, and "step 2 of 6, 14 s left, 1366 frames of 4 identifiers"](./img/fw-can-record.png)

## Firmware

![The Firmware tab: the installed version and the one on GitHub, Install from GitHub and Install from a file, Go back to the previous firmware, the Teensy's own card with Restart Teensy, and Download the report](./img/fw-tab-firmware.png)

- **Install from GitHub** gets the newest version; **Go back** returns to the
  one before. AutoSteer off and the tractor stopped.
- **Download the report** puts everything in one file, to send when something
  goes wrong.

## Do you need a wizard?

No: there is nothing to go through before the first drive, and a wizard would
only show what the module already found. It says what is wrong instead, on this
page and on the app's screen:

| On the app's screen                                       | What to look at                                                                           |
| --------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `TM171 not set up: module page, IMU tab, Fix TM171 setup` | the button **Fix TM171 setup** on the **IMU** tab                                         |
| `GPS receiver on the GPS2 port: move it to GPS`           | the receiver's plug, on the board                                                         |
| `wrong way: check Invert WAS, Motor direction`            | those two, in the app's steer settings                                                    |
| `wheels did not move: WAS plug, motor driver?`            | the driver in the app's steer settings (Cytron, IBT2 or Danfoss), its power, the WAS plug |
| `current sensor at 100 % at rest: is one fitted?`         | untick **Current Turn** in the app when there is none                                     |
