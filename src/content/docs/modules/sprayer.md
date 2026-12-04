---
title: Sprayer module
description: Sprayer_ESP32 runs the sprayer's section valves over Wi-Fi and measures boom pressure and flow; this fork shows them, with alarms, in a strip above the section buttons.
sidebar:
  order: 3
---

## The module

**Sprayer_ESP32** runs a sprayer's section valves over Wi-Fi, on command from
AgOpenWeb or AgOpenGPS (the official machine-module messages):

- on an ESP32 8-relay board (ESP32_Relay_X8), or a plain ESP32 with relay
  modules, up to 16 relays;
- it measures boom pressure and flow;
- it has its own web page for setup, calibration and updates.

The wiring, the first upload, the Wi-Fi setup and a bench test are in the
[Sprayer_ESP32 README](https://github.com/renatorgr/Boards/tree/main/Sprayer/Sprayer_ESP32).
Try its page in the [simulator](https://renatorgr.github.io/Boards/sprayer/).

## The sprayer readout in this fork

While a sprayer module is sending data, a strip above the section buttons
shows:

- the pressure (bar), the flow (L/min), the actual rate (L/ha), and one small
  square per section in the section buttons' colours;
- an alarm, with a sound, for low or high pressure, for a flow that doesn't
  match the open nozzles, and for flow with every section closed;
- a warning when the module doesn't open or close a section the app asked for;
- with a target rate set, the pressure that gives that rate at the current
  speed. It only advises: nothing is regulated.

The settings (target rate, nozzles, pressure limits, flow tolerance) are on the
**module's own web page**, not in AgOpenWeb. The section widths stay in
AgOpenWeb (Configure Tool… › Tool › Sections).

The module sends PGN 160 once a second, and PGN 161 with ISOBUS process data.
The official project would rather handle sprayer data the ISOBUS way, so the
readout lives in this fork for now
([official issue #390](https://github.com/AgOpenGPS-Official/AgOpenWeb/issues/390)).

:::note[Rate control]
The readout shows and warns. It does not regulate the rate: that is for a rate
controller.
:::
