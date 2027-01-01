---
title: A GPS on a trailed implement
description: An AiO board with its own GPS on a trailed implement - where the implement really is, its work sensor as the work switch, and the tractor's line moved so the implement stays on its pass on a slope.
sidebar:
  order: 7
---

AgOpenWeb works out where a trailed implement is from the tractor's position
and the tool's measures: a model. On a slope the real implement slides
downhill of that model, and on a seed drill that is a row of seed in the
wrong place.

This fork can listen to a **second GPS on the implement itself**, on an AiO
board of its own, and:

1. draw where the implement really is beside the model, and record it;
2. take the implement's own work sensor as the work switch;
3. switch the sections and paint the worked area where the implement really
   is;
4. move the tractor's line so the implement stays on its pass.

Each of these is a separate option. Only the last one changes the steering.
What it measured while sowing: [Drill GPS test results](/implements/implement-gps-results/).

:::note[Trailed implements only]
This is for a tool of type **Trailing** (Configure Tool… › Tool › Type).
The steering and the U-turns always use the model. So do the sections and the
painted area, unless
[Sections and painting where it really is](#sections-and-painting-where-it-really-is)
is on.
:::

## The board on the implement

- An AiO v4.5 board with its GPS receiver (a dual antenna works best), running
  the [steer module firmware](/modules/steer-module/) of this fork.
- On its web page: **Settings › Module role › Implement**, then Save. The
  role is taken at the next start. Step by step, with pictures:
  [Implement role](/modules/steer-module/#implement-role-a-gps-on-an-implement).
- Plug it into the tractor's network with a cable. It sends its positions to
  UDP port 9990 and does not steer.

## In AgOpenWeb

**Network IO › Implement GPS** (off at first) listens on UDP 9990. The round (i)
beside it says which firmware the implement's board needs.

- **Antenna height (m)** and **Antenna right of centre (m)**: the position
  antenna's height over the ground, and how far right of the implement's
  centre line it is (left: a minus). A dual's first antenna is on the right.
- **Invert roll** and **Zero roll (on level ground)**: park the implement on
  level ground and zero the roll. Use Invert roll when the roll shown leans to
  the wrong side on a slope.

**Zero roll (on level ground)** asks first, with the zero as it is and as it would
be. Nothing changes until **Confirm**. While the tractor moves, and for a second after,
the button is grey and reads **Stop to zero the roll**. A question left open when the
tractor drives off closes by itself. With the implement's GPS not heard, the zero stays.

**With two antennas on the implement, wait for RTK fixed.** Without it the receiver says 0°,
whatever the roll. **Confirm** then changes nothing, and the message says why (_Next beta._)<!-- next-beta #906 -->. In the
beta of 1 January 2027 and before, that 0 is taken for level.

![The question Zero the implement's roll? Only with the implement standing still on level ground: the roll it reads now becomes level. The zero goes from 0.00° to 0.41°. Below, the buttons Cancel and Confirm](./img/implement-roll-zero-asks.png)

In the betas up to that of 26 December 2026, one touch on the button changed the zero at
once, without a word. It
[happened in a test](/implements/implement-gps-results/#26-december-slope-and-settling-each-pass-driven-once).

The card then shows what is heard (the fix, the rate, the satellites, the
correction age), whether each position was paired with the tractor's position
of the same instant, and where the working centre is against the model.

![The Implement GPS card in Network IO, in two halves side by side. Left: the round (i) beside the name, Implement 3 cm left of the model, the fix heard at 10 Hz with RTK fixed, Same instant as the tractor's fix, the roll and the WORK input, the antenna measures, Invert roll and the grey button Stop to zero the roll, as the tractor moves. Right: Zero by turning round, the options Its WORK input is the work switch and Move the line so the implement stays on it (not ticked), and Sections and painting where it really is (ticked), with Sections and painting by its GPS: 3 cm left of the model](./img/implement-gps-card.png)

_In the app, with test senders playing both receivers. The card is long: its
top half on the left, its bottom half on the right._

### Zero the roll without level ground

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
   implement is from its first spot, green within 15 cm across and 5 m along.
   No marks on the ground are needed: a top view shows the first spot.
3. With all of it green, stand still and press **Turned round: measure the
   second way**: 10 s more.

A board with one antenna and an IMU (`$PANDA`) can do it too. The
second check then reads **One antenna: the last 3 m driven straight onto the
spot, with the IMU's heading**. Drive the last 3 m straight forwards onto the
same spot each way, then stand still and press: that drive gives the heading,
and the IMU shows the implement did not turn.

The zero is put in **Zero roll** and saved, and a message says it with how
much the ground tilts there.

![The Implement Roll Zero card twice. Left, before it starts: Not started, three green checks (RTK fixed, The antennas' heading ($PAOGI, a dual receiver), Standing still), the Zero by turning round button, the steps and Roll zero in use 0.00°. Right, after the first way with the implement turned round: Turned 177.6° in green, a bar from 20° left to 20° right with the green part 5° either side of 180° and the pin just left of the middle, Pointing 2.4° left of turned round (5° at most), From the first spot 9 cm across (15 at most) and 0.8 m along (5 at most), the top view with a green dot for the implement, a ring for the first spot just behind it and a long narrow green zone, Grid 5 m, The first spot: 80 cm behind, 12 cm left, the buttons Turned round: measure the second way and Cancel, and First way: roll 1.60° as sent](./img/implement-roll-zero-card.png)

_In the app, with a test sender playing the implement's board: ready to start,
then turned round, pointing 2.4° left, 9 cm to the side and 80 cm along from the
first spot._

The top view is the implement's own: up is where it points now. The **dot** is
the implement, red off the spot and green on it, the **ring** is the first
spot, and the **green zone** is the room it has, long and narrow. The line
under it says the same in words. The
[tractor's roll zero](/steering/roll-zero/#the-spot-in-a-top-view) has the same
view, with the wheels drawn.

- A way is refused, with a message saying why, when the implement's GPS is not
  RTK fixed or sends no roll, has no dual heading, moves or turns, goes silent
  for 2 s, when the roll wanders (more than 0.3°) or there are fewer than 50
  fixes. The second way is also refused when the turn or the spot is outside
  its limits; the first way is then kept, so there is no need to drive round
  again.
- With one antenna, a way is also refused when the last 3 m were not driven
  forwards onto the spot in the 2 minutes before the press, or were not
  straight, or the implement turned after them (the IMU turned more than 2°).
- The second way must be measured within 30 minutes. **Cancel** stops it. A
  zero of more than 20° is not taken.
- Every run, refused ones too, goes in the
  [calibration history](/steering/calibration-history/).
- The tractor's own roll can be zeroed the same way, in the steer wizard:
  [Zero the roll without level ground](/steering/roll-zero/).

### What it draws and records

- A dashed line on the map beside the model: where the implement really is.
  It is drawn only while the implement's receiver has RTK: solid when RTK
  fixed, pale on RTK float. With plain GPS or DGPS (its corrections not
  arriving) its place is metres out, so it is not drawn, and the card says:
  **The implement's receiver has no RTK (its corrections are not arriving):
  not drawn, its place is metres out**.
- On the roll gauge (lower right of the map), the implement's roll: an orange
  bar over the tractor's green one, with its number under them. It is the roll
  as used, after its **Zero roll**, and + is right side down. It goes away when
  the implement's GPS stops for 2 s or Implement GPS is off.
- The day can be looked at again in the app, pass by pass: see
  [Replay a day](/screen/replay-a-day/).
- One row per position in `ImplementGps/ImplementGps_<date>.csv` in the data
  folder, about 10 MB an hour. The app never deletes these files. Its column
  `tractor_checks` says if the tractor's fix was good (`ok`) or its RTK
  corrections too old (`old_corrections`); only good fixes move the line. The
  column `line_steer` says if
  [the line was being moved](#move-the-line-so-the-implement-stays-on-it): 1
  with the option on, 0 with it off. The column `slip_by_roll_cm` is the
  slip the tractor's roll tells, + right, empty until enough is learned.
  `steer_angle` is the angle AutoSteer asks for, and the last column, `wheel_angle`, the one
  the steer module's sensor read, in degrees, + right. It is empty with no reading in the
  last 0.5 s, and in the simulator.
  A row with nothing worked out says why in its `no_pose` column, such as
  `not_rtk` for the implement's receiver without RTK.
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

## Sections and painting where it really is

The model follows the tractor's pin and never slides, so on a slope a drill
sows a few centimetres off the strip the map paints. With this option, the
sections are switched on and off, and the worked area painted, where the
implement's own GPS puts it.

- The implement turns about the same pin as the model: its place is the
  model's, turned by the difference between the two headings.
- The sections and the painted area move, and the map draws the implement, its
  picture and its section bars at the same place. The steering, the U-turns and
  the guards at the fence stay on the model.
- Its GPS is followed while both receivers are RTK fixed with a position of
  the same instant, and the implement is within 15° of the model. Without that
  for 1 s, the model's place is used again.
- It moves to its GPS's place, and back to the model's, by at most 3° a metre
  driven, so the painted area has no step. Nothing moves while the tractor
  stands still.
- A **Trailing** tool only. With another type the box stays ticked, and the
  card says it is not used.

![The back of a tractor and a trailed seed drill from above, twice, in a bend. Left: the yellow section bar on the drill stands a little to the right of the dashed magenta line, and the green painted strip starts to the left of the drill. Right: the drill is turned a little more, its section bar lies under the dashed line and the green strip starts right behind it](./img/drawn-where-it-is.png)

_The same moment of a drive played back in the app. Left: the drill drawn where
the model has it, up to the beta of 28 December 2026. Right: drawn where its GPS
puts it. The dashed magenta line is where the GPS has the drill in both._

The line under the tick box says what is used:

- **Sections and painting by its GPS: 3 cm left of the model** (or right, or
  on the model).
- **Sections going back to the model's place**, while it eases back.
- **Sections and painting by the model**, and why: no position from its GPS
  for 2 s, no pose of the implement, a receiver is not RTK fixed, the
  tractor's fix is on old corrections or held since RTK was lost, more than
  15° off the model, or no fix of both receivers at the same instant in the
  last second.
- **Not used: the tool is not a trailed one.**

The app's log says each time it starts and stops following the implement's
GPS, so a bug report shows it.

:::caution[Check the measures first]
As for moving the line: measure the antenna's place and zero the roll first. A
wrong measure moves the sections and the painted area by that much.
:::

## Move the line so the implement stays on it

On a slope the implement slides downhill. With this option, its own GPS
measures by how much, and the tractor's line is moved the other way, so the
implement works on the pass.

- The slip is averaged over the last 10 m driven, only in work (its WORK
  input), with both receivers RTK fixed, on a pass.
- **In the first 15 m of a pass** the implement is still swinging in behind the
  tractor, so no slip is measured, nor in the 15 m after a tight bend. The slip
  comes from the tractor's roll instead: from the slips measured before, the
  app learns how far the implement slides for each degree the tractor leans. It
  needs 50 m measured first, so on the first passes of the day the line stays
  on its pass there. What it learned is not saved, and is forgotten with
  another tool or when the antenna's place, a roll zero or the drawbar is
  changed.
- The line moves at most 20 cm, by at most 2 cm a metre, and goes back to its
  pass at each U-turn. With the tractor standing still it stays where it is (_Next beta._)<!-- next-beta #906 -->.
- The card shows how far the line is moved. With the option off, it shows how
  far it would move.
- Tried on a side slope on 24 December 2026: more than 5 cm off the line for 9 % of
  the way instead of 26 %, after the first 25 m of each pass, by the drill's own
  GPS: see [the
  test](/implements/implement-gps-results/#24-december-the-line-shift-off-and-on-on-a-side-slope).
- To compare the two on a slope, drive with it off and then on: the day's file
  says which rows had it on (`line_steer`), and the app's log says each time
  it is switched.

![Drawing, top view of a tractor and a trailed drill on a slope. Left, option off: the tractor is on its line, the drill slides downhill, and a strip is left unsown beside the last pass. Right, option on: the tractor's line is moved up the slope by the drill's slip, and the drill works on its pass.](./img/extra-line-shift.svg)

_Drawing, not to scale: a drill sliding downhill, without and with the line moved._

:::caution[Check the measures first]
Measure the antenna's place and zero the roll before you turn this on, then drive a
straight pass both ways on level ground: the card should read about 0. A wrong
measure moves the line by that much. If it reads the same to one side both ways,
check the antenna's place [with a
tape](/implements/implement-gps-results/#the-drill-pulls-5-cm-to-the-left): the
drill tried here really pulls 5 cm to the left. With this on, set the tool's offset
only for a tool that is really built to one side: the pull is already taken care of.
:::

Replaying a day's file from a 3 m drill: the drill's error went from 4.6 cm
on average to 0.4 cm, and the time it was more than 10 cm off from 12.9 % to
4.0 %. It has been on in the tractor since 8 December. The antennas' places,
the same charts for every day, side by side, and what else the logs showed are on
[Drill GPS test results](/implements/implement-gps-results/).

## Security

Port 9990 has no password, like port 9999 that the modules use. With **Its
WORK input is the work switch** on, a device on the tractor's network that
sends on port 9990 can switch the sections. Keep the tractor's network for the
tractor's own devices.
