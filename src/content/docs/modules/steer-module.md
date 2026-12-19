---
title: Steer module (AiO v4.5)
description: The v4.5_AiO_WEB Teensy firmware for the AiO v4.5 boards, with its own web page, and the XIAO ESP32 program with its own Wi-Fi network and a Wi-Fi bridge for a tablet with no network cable.
sidebar:
  order: 2
---

**v4.5_AiO_WEB** is firmware for the Teensy 4.1 on the **AiO v4.5** boards
(Micro and Standard). It is the official AgOpenGPS AiO v4 firmware with
additions. Full details:
[v4.5_AiO_WEB README](https://github.com/renatorgr/Boards/tree/main/Firmware/v4.5_AiO_WEB).

## What it adds

- **A web page on the module** (`http://192.168.5.126/` or
  `http://aio.local/`): status, messages, settings, GPS, IMU and firmware.
- **Firmware updates from the page**: a `.hex` file, or straight from GitHub.
  The running firmware stays if anything fails.
- **The GPS receiver set up by itself**: it finds the baud rate, identifies the
  receiver (F9P, X20P, UM982, a second F9P) and loads the settings it needs.
- **New receiver firmware without opening the box**: u-blox's update program
  on a PC reaches the receiver through the module
  ([below](#new-receiver-firmware-over-the-network)).
- **TM171, BNO085 or LSM6DSK320X IMU**, found at start-up, with the TM171's
  calibration and settings on the page. The LSM6DSK320X (since 18 December 2026) is a small board in the AiO v4.5 Micro's BNO085 slot, read on I2C like
  a BNO085; not tried with a real chip yet.
- **A second wheel angle from an IMU on the wheel**, for testing only: shown
  on the page beside the WAS, never used to steer
  ([below](#wheel-imu-test)).
- **Safety**: a WAS voltage check (a broken wire blocks AutoSteer), outputs off
  at once on a crash, and the reason AutoSteer went off sent to the app's
  screen.
- **Each side's own Minimum To Move and a left and right balance**, set by this
  fork's [Tune the Wheel Response](/steering/tuning/#each-side-on-its-own).
  With AgOpenGPS or the official app these stay at 0, and nothing changes.

## First install

1. Connect the Teensy by USB, open the `.hex` file in Teensy Loader, and press
   the button on the Teensy.
2. Open the module's page in a browser on the same network.
3. After that, update from the page's **Firmware** tab.

## Implement role: a GPS on an implement

A spare AiO board on a trailed implement, on the tractor's network, can be the
implement's own GPS:

1. Open the module's page (`http://aio.local/` or `x.x.x.126`) and go to the
   **Settings** tab.
2. In **Module role**, choose **Implement**.
3. Press **Save** at the bottom of the tab, and **OK** to the question.
4. The card now says **Implement saved: it takes effect when the module
   restarts.** Press **Restart now**, and **OK**.

![The Module role card on the Settings tab: This module is on Implement, and under it Implement saved: it takes effect when the module restarts, with a Restart now button](./img/fw-role-saved.png)

![The two questions, side by side. Left, after Save: Make this module an implement's GPS? After the restart it never steers, and its positions go to UDP 9990 (Network IO > Implement GPS in renatorgr/AgOpenWeb), never to the program as the tractor's GPS. Never on the tractor's own module. Right, after Restart now: Restart the Teensy now? GPS stops for a few seconds. Each with Cancel and OK](./img/fw-role-ok.png)

After the restart the page is at `x.x.x.130` (`http://aio-implement.local/`).
Its title reads **Teensy · Implement** (**Teensy · Tractor** on the tractor's
module), with an orange band along the top, and the Status tab opens with
**Implement mode**:

![The top of the page after the restart: an orange band along the top, then Teensy · Implement, v4.5_AiO_WEB, 192.168.5.130; under the tabs, the green note Implement mode: this module is a GPS on an implement. Its positions go to UDP 9990, 10 a second, where renatorgr/AgOpenWeb reads them (Network IO > Implement GPS), never as the tractor's GPS (9999); it answers no hello and never steers. WORK input closed to ground, sent as W1 at the end of each position](./img/fw-role-status.png)

_In the [module page simulator](https://renatorgr.github.io/Boards/teensy/),
with a dual F9P and a TM171, in its light theme._

- It sends its positions to UDP 9990, ten a second, with its **WORK** input at
  the end of each.
- It sends nothing to the app's port 9999 and **never steers**.
- This fork reads port 9990 in **Network IO › Implement GPS**.
- Never choose **Implement** on the tractor's own module. To undo it, choose
  **Tractor** the same way: Save, OK, Restart now.

What the app does with it: [A GPS on a trailed implement](/implements/implement-gps/).

## New receiver firmware over the network

A u-blox receiver (X20P, F9P) takes new firmware only on the port wired to
the Teensy, so it used to mean opening the box. The **GPS** tab's card
**Receiver firmware update over the network** lets u-blox's update program
on a PC on the tractor's network talk to the receiver through the module. The
Teensy only passes the bytes on: u-blox's own program on the PC does the
update.

The card starts closed, as one line, when every receiver already has the
right firmware (F9P: HPG 1.13; X20P: HPG 2.12 or newer) or is a UM982: tap
the line to open it. It opens by itself for a receiver on another firmware
(the line says which, and what it should be), an unknown u-blox receiver, or
with the bridge on.

![The card Receiver firmware update over the network, closed: one green line, HPG 1.13 on the ZED-F9P (GPS port), HPG 1.13 on the ZED-F9P (GPS2 port): the right firmware, nothing to update](./img/fw-rx-bridge-closed.png)

1. Park the tractor, with AutoSteer off and the PC on the network cable (not
   through the XIAO).
2. Choose the **Port**: **GPS** for the receiver (or the first F9P of two),
   **GPS2** for the second F9P. **Speed for port 2218** is the receiver's
   speed: 460800 after the module's settings, 38400 from the factory.
3. Press **Start the bridge**, and **OK**. While it is on, the module does not
   steer and sends no GPS to the app.
4. On the PC, use the card's **The update command** (under **Start the
   bridge**):
   - Two files go in **Downloads**. **Download ubxfwupdate.exe** gives
     u-blox's update program (version 24.11, one file, nothing to install).
     The firmware: for an F9P, **Download UBX113.bin** (HPG 1.13, the
     firmware the AgOpenGPS settings are made for, the same file for a single
     F9P and both of a pair, one at a time with Stop in between); for the
     X20P, the newest HPG from u-blox's ZED-X20P page (HPG 2.12 on
     13 December 2026). Both buttons take the files from AOGConfigOMatic's
     GitHub, at one fixed commit, so they cannot change. A UM982 is a
     Unicore receiver: u-blox's program does not update it.
   - The card shows the program and the firmware file on their own lines,
     with the folder they are in. **Another folder or another file** takes
     another place, for a browser that saves elsewhere or u-center 2's copy
     of the program.
   - The easiest way: press **Download the update file (.bat)** and
     double-click it in Downloads. It fetches the program and `UBX113.bin` if
     they are not there yet, checks them by their SHA-256, asks the module
     whether the bridge is on with that port and speed, runs the update and
     keeps its window open with the result, SUCCESS or FAILED. The first
     time, Windows may say it protected the PC: **More info**, **Run
     anyway**.
   - Or press **Copy the command** and paste it in the Windows **Command
     Prompt** (cmd, not PowerShell) with no u-center connected. The command
     itself is folded under **The whole command**: the module's address,
     port **2218**, the bridge's speed and the receiver's safe boot.
   - It takes about 40 s for an X20P, until it says **Firmware Update
     SUCCESS**.
5. When it is done, press **Stop**: the Teensy restarts and checks the
   receiver as at start-up. The receiver comes back with its factory
   settings, and the Teensy loads the AgOpenGPS settings into it by itself.
   With nothing from the PC for 15 minutes it stops by itself the same way.
   If a program on the PC is still connected (an update running), Stop first
   asks for a tick on **Stop it anyway**, so an update is not cut by mistake.
   If the GPS tab still shows no receiver data a minute after Stop, cut the
   board's power for 10 s. The `.bat` file says the same after its SUCCESS
   line.
6. If it fails, download the report from the **Firmware** tab before Stop.
   **Version poll failed** at once means the receiver sits in its loader after
   a failed try: cut the board's power for 10 s, then start again.

The card's **Other programs** says what else can reach the receiver: u-center
2 with a **TCP connection** to port **2218**, to look at the receiver (its own
firmware update does not work there, as it does not use the safe boot the
update needs), and programs that need a COM port (u-center for the F9P,
AOGConfigOMatic) through a program on the PC that makes one over the network
(RFC 2217) to port **2217**, not tried for an update yet.

![The card Receiver firmware update over the network, opened by itself for an X20P: an orange line, HPG 2.11 on the ZED-X20P: HPG 2.12 is out. The update command is below. Then what the card does, State off, Port GPS, Speed for port 2218 at 460800 and the button Start the bridge. Under it, The update command: the firmware from u-blox's ZED-X20P page, saved in Downloads; Program ubxfwupdate.exe in Downloads; Firmware file UBX_20_HPG212….bin in Downloads; the buttons Download ubxfwupdate.exe, Download the update file (.bat) and Copy the command; Another folder or another file and The whole command, folded; five steps; and Other programs, folded](./img/fw-rx-bridge-card.png)

While the bridge is on, every tab of the page says so at the top:

![The top of the page with the bridge on: Teensy · Tractor, v4.5_AiO_WEB, 192.168.5.126, the tabs, and a red note: Receiver bridge on (GPS tab): steering off, no GPS to the program. Stop it there when the update is done; it ends by itself after 15 min with nothing from the PC](./img/fw-rx-bridge-warning.png)

The buttons the module refuses while the bridge is on are greyed out: the
Firmware tab's installs, the Settings tab's Save, Restore defaults and the
notes' Save, the GPS tab's reads and checks, and the IMU tab's. The Settings,
GPS, IMU and Firmware tabs say why:

![The Firmware tab with the bridge on: under the tabs, the orange note Some buttons are greyed out while the receiver bridge is on (GPS tab): stop it there first. In the Teensy Firmware card, Install from GitHub, Install from a file… and Go back to the previous firmware are greyed out; Restart Teensy, in the This Teensy card, is not](./img/fw-rx-bridge-greyed.png)

_In the [module page simulator](https://renatorgr.github.io/Boards/teensy/),
with an X20P (the closed card: two F9P), the tractor parked, in its
light theme._

- The bridge does not start during a TM171 calibration, nor while the
  receiver is being checked, read or set up.
- A cut in the middle (power, cable, the PC) does not harm a u-blox receiver:
  start the bridge and the update again.
- A receiver card that says the firmware is wrong now points to this card.
- In the Boards firmware since 13 December 2026; the download buttons, the
  `.bat` file and the card that starts closed since 17 December 2026. That day the card's command
  (`ubxfwupdate` straight on port 2218, with the safe boot) updated an X20P
  from HPG 2.11 to 2.12 in 38 s. u-center 2's own update had failed over the
  network first. A receiver left in its safe boot mode comes back on its old
  firmware once the board's power is switched off and on.
- On 19 December 2026 the `.bat` file updated a second X20P, on another
  board, from HPG 2.11 to 2.12. After Stop it stayed silent until the board's
  power was cut for 10 s; then it came back at 38400, and the Teensy loaded
  the AgOpenGPS settings into it by itself (10 Hz). The card and the `.bat`
  file have said so since that day.

## Wheel IMU (test)

A second wheel angle, from an IMU fitted on the steered wheel's knuckle, beside
the WAS. **Test only**: the module shows it on its page and keeps the last 5
minutes, but never steers with it. If the tests show it right (within about
0.5° driving straight and 1° in turns), a later version may steer with it, or
use it to check the WAS.

- **The node**: a small board in a box on the knuckle, with an ESP32-C3 and
  its own IMU (an ST LSM6DSK320X), on the CAN bus with the Keya (CAN3,
  250 kbit/s, AmpSeal pins 16 CAN H and 17 CAN L). A TM171 wired to the board
  is used in place of its chip when it sends at power-up. The board is drawn
  but not yet made:
  [WheelImu_Board](https://github.com/renatorgr/Boards/tree/main/WheelImu_Board),
  and its program
  [WheelImu_Node](https://github.com/renatorgr/Boards/tree/main/Firmware/WheelImu_Node).
  There is nothing to set: the module finds the node by its first frame and
  says so in its messages.
- **How the angle is found**: the wheel's IMU turns with the tractor and with
  the wheels, the tractor's own IMU (TM171, BNO085 or LSM6DSK320X) only with the tractor.
  The difference is the wheel angle.
- **What it learns after every start**, from the GPS while you drive: which
  way the node turns (in the first turn), the zero (driving straight above
  2 km/h, from the tractor's turn rate, its speed and the wheelbase the app
  sends), each side's scale (in gentle curves of 4° to 15°: U-turns are too
  sharp) and the drift after each U-turn.
- It needs the tractor's IMU and its direction, which the IMU card learns in
  the first turn (or set it on the **Settings** tab). Set the tractor's TM171
  to 100 Hz on the **IMU** tab for the best result.
- A frame lost for 0.2 s, the node's IMU silent or a jump in its angle: the
  wheels may have turned meanwhile, so the zero is learned again before the
  angle counts.

The card **Wheel IMU (test)** on the **Status** tab shows only when a node is
heard:

![The card Wheel IMU (test): the angle -0.9° in large figures, then WAS now -1.1°, Difference 0.1°, State ready (test only) in green, Angle from the GPS -1.1°, Zero 1.36° learned 53 s, Scale left / right not learned yet, Drift per turn (left / right) not measured yet, Node (CAN) 100 frames/s with 2 missed, node v2, Its IMU the board's chip (LSM6DSK320X) at 100 Hz, the note Test only: this angle is never used to steer, and the button Save the last 5 minutes (CSV)](./img/fw-wheel-imu-card.png)

_In the [module page simulator](https://renatorgr.github.io/Boards/teensy/)
with **Wheel IMU (test)** ticked, about two minutes after the start, before the
scale is learned._

- **Its IMU**, the card's last line, says which IMU the node uses: the
  board's chip (LSM6DSK320X) with its rate, or a TM171 with its rate and its
  QoS out of 5.
- If the node starts again with the other IMU, the module says so in its
  messages and learns everything again, which way it turns too: the other IMU
  may be fitted another way up, and its scale and drift are its own.

- **Save the last 5 minutes (CSV)** downloads 10 rows a second: time, WAS,
  IMU, angle from the GPS, the angle asked for, speed, zero and flags. Drive a
  few passes and U-turns, save it and send it: that is the test.
- A module in the implement role notes the node and does nothing with it.
- In the Boards firmware since 18 December 2026.

## The XIAO on the GPS2 port

A Seeed **XIAO ESP32C3 or ESP32S3** on the AiO's GPS2 port runs the
[v4.5_XIAO_ESP32 program](https://github.com/renatorgr/Boards/tree/main/Firmware/v4.5_AiO_WEB/v4.5_XIAO_ESP32).
Its version must match the Teensy firmware's.

- **Its own Wi-Fi network** (`XIAO-xxxx`) with a page for a phone: see what the
  module is doing in the cab or beside the tractor, without the tablet.
- **Wi-Fi bridge**, for a tablet with no network cable to the module: the
  tablet joins the XIAO's network and the app reaches the module through it.
  A router's Wi-Fi holds the modules' broadcasts back; the XIAO sends straight
  to the tablet. Off at first, and only with a password of your own, as
  whoever is on that network can steer the tractor.
- The sprayer and seed drill modules can join the XIAO's Wi-Fi on a tractor
  with no router.

An adapter board for the GPS2 socket is in the same repository (KiCad, ready
to order).
