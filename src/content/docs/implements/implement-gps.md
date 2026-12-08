---
title: A GPS on a trailed implement
description: An AiO board with its own GPS on a trailed implement - where the implement really is, its work sensor as the work switch, and the tractor's line moved so the implement stays on its pass on a slope.
sidebar:
  order: 6
---

AgOpenWeb works out where a trailed implement is from the tractor's position
and the tool's measures: a model. On a slope the real implement slides
downhill of that model, and on a seed drill that is a row of seed in the
wrong place.

This fork can listen to a **second GPS on the implement itself**, on an AiO
board of its own, and:

1. draw where the implement really is beside the model, and record it;
2. take the implement's own work sensor as the work switch;
3. move the tractor's line so the implement stays on its pass.

Each of these is a separate option. Only the third one changes the steering.
What it measured while sowing: [Drill GPS test results](/implements/implement-gps-results/).

:::note[Trailed implements only]
This is for a tool of type **Trailing** (Configure Tool… › Tool › Type).
Sections, the painted area and the U-turns still use the model.
:::

## The board on the implement

- An AiO v4.5 board with its GPS receiver (a dual antenna works best), running
  the [steer module firmware](/modules/steer-module/) of this fork.
- On its web page: **Settings › Module role › Implement**, then Save. The
  role is taken at the next start.
- Plug it into the tractor's network with a cable. It sends its positions to
  UDP port 9990 and does not steer.

## In AgOpenWeb

**Network IO › Implement GPS** (off at first) listens on UDP 9990.

- **Antenna height (m)** and **Antenna right of centre (m)**: the position
  antenna's height over the ground, and how far right of the implement's
  centre line it is (left: a minus). A dual's first antenna is on the right.
- **Invert roll** and **Zero roll (on level ground)**: park the implement on
  level ground and zero the roll. Use Invert roll when the roll shown leans to
  the wrong side on a slope.

The card then shows what is heard (the fix, the rate, the satellites, the
correction age), whether each position was paired with the tractor's position
of the same instant, and where the working centre is against the model.

![The Implement GPS card in Network IO: Implement 5 cm left of the model, the fix heard 10 a second with RTK fixed, the roll and the WORK input, then the antenna measures, Invert roll, Zero roll and the two options](./img/implement-gps-card.png)

_In the simulator, with a test sender playing the implement's board._

### Zero the roll without level ground

:::note[Next beta]
<!-- next-beta #651 -->
<!-- next-beta #653 -->

Not in the beta of 7 December 2026.
:::

With no level place for the implement, **Zero by turning round…** (under Zero
roll) opens the card **Implement Roll Zero**. Turned round on the same spot, the
ground's roll reads the other way while the board's own mounting error reads
the same, so the mean of the two ways is the zero. The card has no dark
background: the map shows while the implement is turned round.

1. Lift the implement and stand still. The card's three checks must be green:
   **RTK fixed**, **The antennas' heading** (a dual receiver, `$PAOGI`) and
   **Standing still**. Press **Zero by turning round**: the roll is averaged for
   10 s.
2. Turn round on the same spot. The card shows how far it is turned, on a bar
   from 20° left to 20° right of turned round, green within 5°, and how far the
   implement is from its first spot, green within 50 cm across and 5 m along.
   No marks on the ground are needed.
3. With all of it green, stand still and press **Turned round: measure the
   second way**: 10 s more.

The zero is put in **Zero roll** and saved, and a message says it with how
much the ground tilts there.

![The Implement Roll Zero card twice. Left, before it starts: Not started, three green checks (RTK fixed, The antennas' heading ($PAOGI, a dual receiver), Standing still), the Zero by turning round button, the steps and Roll zero in use 0.00°. Right, after the first way with the implement turned round: Turned 177.7° in green, a bar from 20° left to 20° right with the green part 5° either side of 180° and the pin just right of the middle, Pointing 2.3° right of turned round (5° at most), From the first spot 12 cm across (50 at most) and 0.8 m along (5 at most), the buttons Turned round: measure the second way and Cancel, and First way: roll 1.59° as sent](./img/implement-roll-zero-card.png)

_In the app, with a test sender playing the implement's board: ready to start,
then turned round 2.3° past and 12 cm from the first spot._

- A way is refused, with a message saying why, when the implement's GPS is not
  RTK fixed or sends no roll, has no dual heading, moves or turns, goes silent
  for 2 s, when the roll wanders (more than 0.3°) or there are fewer than 50
  fixes. The second way is also refused when the turn or the spot is outside
  its limits; the first way is then kept, so there is no need to drive round
  again.
- The second way must be measured within 30 minutes. **Cancel** stops it. A
  zero of more than 20° is not taken.
- Every run, refused ones too, goes in the
  [calibration history](/steering/calibration-history/).

### What it draws and records

- A dashed line on the map beside the model: where the implement really is.
- On the roll gauge (lower right of the map), the implement's roll: an orange
  bar over the tractor's green one, with its number under them. It is the roll
  as used, after its **Zero roll**, and + is right side down. It goes away when
  the implement's GPS stops for 2 s or Implement GPS is off.
  (_Next beta._)<!-- next-beta #648 -->
- One row per position in `ImplementGps/ImplementGps_<date>.csv` in the data
  folder, about 10 MB an hour. The app never deletes these files. Its last
  column, `tractor_checks`, says if the tractor's fix was good (`ok`) or its
  RTK corrections too old (`old_corrections`); only good fixes move the line.
- A bug report holds the last 5 minutes of that day's file.

Only one board is followed: a second one sending on the same port is said on
the card and not used.

## Its WORK input is the work switch

A sensor on the implement (in work or lifted, such as a sensor on a drill
wheel) wired to the **WORK** input of the implement's board can take the place
of the tractor module's work switch:

- The sections go on and off with the implement's own sensor, as
  **Configure Tool… › Tool › Switches › Work switch** is set.
- With the board silent for 2 s, or a firmware that does not send the input, it
  reads as **not in work**: the sections go off and a message says why.

## Move the line so the implement stays on it

On a slope the implement slides downhill. With this option, its own GPS
measures by how much, and the tractor's line is moved the other way, so the
implement works on the pass.

- The slip is averaged over the last 10 m driven, only in work (its WORK
  input), with both receivers RTK fixed, on a pass.
- The line moves at most 20 cm, by at most 2 cm a metre, and goes back to its
  pass at each U-turn.
- The card shows how far the line is moved. With the option off, it shows how
  far it would move.

![Drawing, top view of a tractor and a trailed drill on a slope. Left, option off: the tractor is on its line, the drill slides downhill, and a strip is left unsown beside the last pass. Right, option on: the tractor's line is moved up the slope by the drill's slip, and the drill works on its pass.](./img/extra-line-shift.svg)

_Drawing, not to scale: a drill sliding downhill, without and with the line moved._

:::caution[Check the measures first]
Measure the antenna's place and zero the roll before you turn this on, then
drive a straight pass both ways on level ground: the card should read about 0.
A wrong measure moves the line by that much.
:::

Replaying a day's file from a 3 m drill: the drill's error went from 3.8 cm
on average to 0.4 cm, and the time it was more than 10 cm off from 10.0 % to
3.7 %. It has not been driven on a tractor yet. The antennas' places, the
charts of both days of sowing and what else the logs showed are on
[Drill GPS test results](/implements/implement-gps-results/).

## Security

Port 9990 has no password, like port 9999 that the modules use. With **Its
WORK input is the work switch** on, a device on the tractor's network that
sends on port 9990 can switch the sections. Keep the tractor's network for the
tractor's own devices.
