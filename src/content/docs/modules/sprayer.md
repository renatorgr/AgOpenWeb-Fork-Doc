---
title: Sprayer module
description: Sprayer_ESP32 runs the sprayer's section valves over Wi-Fi and measures boom pressure and flow; this fork shows them, with alarms, in a box above the section buttons.
sidebar:
  order: 5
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

While a sprayer module is sending data, a box above the section buttons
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

From version 0.10.47 of the module, a save on that page sends only what you changed on it. Before,
a page left open on a phone could put an old maximum pressure back. With no answer from the
module, the readings on the page go pale.

The module sends PGN 160 at 1 Hz, and PGN 161 with ISOBUS process data.
The official project would rather handle sprayer data the ISOBUS way, so the
readout lives in this fork for now
([official issue #390](https://github.com/AgOpenGPS-Official/AgOpenWeb/issues/390)).

### All in one box

Everything of the sprayer is on one line: the readings, with the target beside
the L/ha, the section squares, the pressure to set, and what is left in
[the tank](#the-tank-what-is-left-and-where-it-runs-out). With no tank filled, it
shows the litres sprayed instead.

![The sprayer's box four times, one under the other. Without an alarm: 3.2 bar, 12.4 L/min, 204 / 200 L/ha, five green squares, set 3.1 bar, Tank ≈ 401 L, 1.34 ha. Low pressure: a red frame, and only 0.8 bar Low pressure is red. Two alarms: 0.8 bar Low pressure and 6.1 L/min Flow too low are red. No data: No data from the sprayer in red first, and the last readings in grey](./img/sprayer-box.png)

_Made-up readings, in the simulator._

In an alarm, only the reading that is wrong is red, with the reason beside it,
and the box gets a red frame. Two alarms mark two readings. When the module stops
sending, that is said first and the last readings turn grey.

## The tank: what is left and where it runs out

Give the tank its size and the app tells you how far it goes. It works with or
without a sprayer module, and nothing of it shows until the size is given.

1. **Once:** open Configure Tool… › Tool › Type › **Sprayer Tank…** and fill in
   the tank's size, the litres the pump can't reach and the planned L/ha. They
   are saved with the tool profile, so each sprayer has its own tank. The button is
   there only for a sprayer's picture, a tool with no picture on the map or one that
   has a tank already.
2. **At each fill:** tap the tank's level, over the section buttons, then **Tank
   Full**. When it is not filled to the top, type the litres in it and tap
   **Set**.
3. **While you spray:** the level says the litres left and the hectares they do.
   When the tank runs out on this pass, it also says in how many metres, and a
   red bar across the pass shows the place.

![The Sprayer Tank panel: ≈ 10 L left of 600 L, enough for 0.05 ha at 200 L/ha, the button Tank Full (600 L), a box for the litres in the tank now with Set, Take the Ring Off, and the settings Tank size 600 L, Pump can't reach 10 L, Planned 200 L/ha](./img/sprayer-tank-panel.png)

![The map with the tractor in the middle of a pass and a short red bar across the same pass further on, where the tank runs out](./img/sprayer-tank-runs-out.png)

- **How it counts:** the litres the sprayer module's flow meter counts. With no
  module, or one that does not count, it is the ground sprayed times the planned
  L/ha, shown with ≈.
- **It tells you once a tank:** at the start of a pass, that the tank does this
  pass but not the next, or that it runs out on this one; when a tenth is left;
  and when it is empty by the count.
- **After a refill**, a blue ring on the map marks where you stopped spraying. It
  goes when you spray on from there, or with **Take the Ring Off**.
- The count is kept when AgOpenWeb closes.
- It only tells you. The sections, the module and the steering are not touched.

:::caution[Not tried in the field yet]
It has been tried in the simulator and with a pretend module only. Check it against the
tank's own level for the first fills.
:::

:::note[Rate control]
The readout shows and warns. It does not regulate the rate: that is for a rate
controller.
:::
