---
title: Seed drill module
description: Seeder_ESP32 runs a 19-section no-till seed drill, one linear actuator per section, over the tractor's network cable, on the Relay24_ESP32 board or a KC868-A32.
sidebar:
  order: 6
---

**Seeder_ESP32** runs the sections of a no-till seed drill, one 12 V linear
actuator per section, over the tractor's network cable, on command from
AgOpenWeb or AgOpenGPS. Sections 17 and up use the official machine message
for more than 16 sections (PGN 229).

Two boards:

- **Relay24_ESP32**, a board in the same repository: an ESP32 DevKitC with 24
  DPDT relays that drive the actuators both ways, a network socket and 12 V in.
  Designed and checked in KiCad, with the files to order it from JLCPCB.
- A **KinCony KC868-A32** (ESP32, 32 relays, network socket), each relay
  switching an external DPDT relay.

:::caution[Not run on a board yet]
The program and the board have been checked in tests and in KiCad, not on a
real board. Bench test it first.
:::

Choosing the board, the wiring, the end switches, the first upload and a bench
test are in the
[Seeder_ESP32 README](https://github.com/renatorgr/Boards/tree/main/Seeder/Seeder_ESP32).
Try its page in the [simulator](https://renatorgr.github.io/Boards/seeder/).

From version 0.2.32, a save on that page sends only what you changed on it, and the readings go
pale when the module does not answer.

## The drill's GPS and work sensor

A second AiO board on the drill, in its Implement role, gives the drill's own
position and a work sensor (a wheel that lifts with the drill). See
[A GPS on a trailed implement](/implements/implement-gps/) and what it
measured while sowing: [Drill GPS test results](/implements/implement-gps-results/).
