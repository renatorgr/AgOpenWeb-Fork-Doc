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
- **New receiver firmware without opening the box**: u-center on a PC reaches
  the receiver through the module
  ([below](#new-receiver-firmware-over-the-network)).
- **TM171 or BNO085 IMU**, found at start-up, with the TM171's calibration and
  settings on the page.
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
**Receiver firmware update over the network** lets u-center on a PC on the
tractor's network talk to the receiver through the module. The Teensy only
passes the bytes on: u-blox's own tool on the PC does the update.

1. Park the tractor, with AutoSteer off and the PC on the network cable (not
   through the XIAO).
2. Choose the **Port**: **GPS** for the receiver (or the first F9P of two),
   **GPS2** for the second F9P.
3. Press **Start the bridge**, and **OK**. While it is on, the module does not
   steer and sends no GPS to the app.
4. On the PC, as the card's **How to connect u-center** says:
   - u-center 2 (X20P): add a **TCP connection** to the module's address,
     port **2218**, then update as on a USB cable. **Speed for port 2218** is
     the receiver's speed: 460800 after the module's settings, 38400 from the
     factory.
   - u-center for the F9P, AOGConfigOMatic or u-blox's update tool need a COM
     port: a program on the PC makes one over the network (RFC 2217) to the
     module's address, port **2217**.
   - u-blox's update tool, `ubxfwupdate`, can also go straight to port
     **2218** with `-p <module address>:2218` (for example
     `-p 192.168.5.126:2218`), with no COM port program. It sets the speeds
     of the update itself.
5. When it is done, press **Stop**: the Teensy restarts and checks the
   receiver as at start-up, and loads its settings again if the new firmware
   came with the factory ones. With nothing from the PC for 15 minutes it
   stops by itself the same way.

![The card Receiver firmware update over the network, with the bridge on: State ON, GPS port: steering off, no GPS to the program; PC waiting for u-center (port 2218 or 2217); Speed now 460800 baud; Bytes 0 B to the receiver, 0 B back; Ends by itself after 15 min more with nothing from the PC. Then Port GPS, Speed for port 2218 at 460800, the button Stop (the Teensy restarts), Bridge on: connect u-center now, and How to connect u-center opened with its three steps](./img/fw-rx-bridge-card.png)

While it is on, every tab of the page says so at the top:

![The top of the page with the bridge on: Teensy · Tractor, v4.5_AiO_WEB, 192.168.5.126, the tabs, and a red note: Receiver bridge on (GPS tab): steering off, no GPS to the program. Stop it there when the update is done; it ends by itself after 15 min with nothing from the PC](./img/fw-rx-bridge-warning.png)

The buttons the module refuses while the bridge is on are greyed out: the
Firmware tab's installs, the Settings tab's Save, Restore defaults and the
notes' Save, the GPS tab's reads and checks, and the IMU tab's. The Settings,
GPS, IMU and Firmware tabs say why:

![The Firmware tab with the bridge on: under the tabs, the orange note Some buttons are greyed out while the receiver bridge is on (GPS tab): stop it there first. In the Teensy Firmware card, Install from GitHub, Install from a file… and Go back to the previous firmware are greyed out; Restart Teensy, in the This Teensy card, is not](./img/fw-rx-bridge-greyed.png)

_In the [module page simulator](https://renatorgr.github.io/Boards/teensy/),
with an X20P, the tractor parked, in its light theme._

- The bridge does not start during a TM171 calibration, nor while the
  receiver is being checked, read or set up.
- A cut in the middle (power, cable, the PC) does not harm a u-blox receiver:
  start the bridge and the update again.
- A receiver card that says the firmware is wrong now points to this card.
- In the Boards firmware since 13 December 2026. First tries with an X20P
  that day: u-center 2 on port 2218 read the receiver well, but its own
  update did not work over the network. `ubxfwupdate` straight on port 2218
  is the way being tried now. A receiver left in its safe boot mode comes back
  on its old firmware once the board's power is switched off and on.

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
