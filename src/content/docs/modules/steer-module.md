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
implement's own GPS: **Settings › Module role › Implement**, Save, and restart
the module.

- It sends its positions to UDP 9990, ten a second, with its **WORK** input at
  the end of each.
- It sends nothing to the app's port 9999 and **never steers**.
- It is at `x.x.x.130`, its page at `http://aio-implement.local/`.

What the app does with it: [A GPS on a trailed implement](/implements/implement-gps/).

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
