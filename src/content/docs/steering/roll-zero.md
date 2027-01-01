---
title: Zero the roll without level ground
description: The tractor's roll zero found by measuring it standing one way, then turned round with the rear wheels on the same marks, in the steer wizard or from Roll Correction and Vehicle › Roll.
sidebar:
  order: 3
---

**Zero Roll** in the steer wizard's **Roll Calibration** step needs level
ground, and ground that looks level may not be. The step now also has **No
level ground › Zero by turning round**. Turned round on the same spot, the
ground's roll reads the other way, while the receiver's own mounting error
reads the same: the mean of the two ways is the zero, and the ground's roll
cancels.

It needs the tractor's GPS RTK fixed, with a heading: a dual receiver sending
`$PAOGI`, or one antenna with an IMU's heading (a `$PANDA` sentence's or the
steer module's). The roll measured is the one the app uses, the receiver's or the steer module's IMU. Under the button
the step shows three checks, green or red: **RTK fixed**, **The antennas'
heading ($PAOGI, a dual receiver)** and **Standing still** (or **The tractor's
GPS is not heard**).

1. Stand still with the three checks green. Mark where the rear wheels stand,
   and press **Zero by turning round**: the roll is averaged for 10 s.
2. Turn round and put the rear wheels on the marks, swapped: each wheel on the
   other's mark. The step shows how far the tractor is turned, on a bar from
   20° left to 20° right of turned round, green within 5°, and how far the rear
   axle is from its first spot, green within 15 cm across and 25 cm along. A
   [top view](#the-spot-in-a-top-view) shows the marks and the wheels.
3. With all of it green, stand still and press **Turned round: measure the
   second way**: 10 s more.

With one antenna, the second check reads **One antenna: the last 3 m driven
straight onto the spot, with the IMU's heading**. Drive the last
3 m straight forwards onto the marks each way, then stand still and press:
that drive gives the heading, and the IMU shows the tractor did not turn.

The zero goes in **Roll Zero Offset**, and the step says it with how much the
ground tilts there. It is saved when the wizard ends, as Zero Roll is.

![The Roll Calibration step after the first way, with the tractor turned round: Invert roll Off, Zero Roll, Roll Zero Offset 0.00, then No level ground with the buttons Turned round: measure the second way and Cancel, First way measured: turn round, three green checks (RTK fixed, The antennas' heading ($PAOGI, a dual receiver), Standing still), Turned 177.9° in green, a bar from 20° left to 20° right with the green part 5° either side of 180° and the pin just right of the middle, Pointing 2.1° right of turned round (5° at most), Rear axle from the first spot: 8 cm across (15 at most), 15 cm along (25 at most), the top view with the rear wheels almost on the first way's marks, drawn green, The marks: 14 cm ahead, 8 cm left, and the first way's roll, 1.20° as sent](./img/tractor-roll-zero-turned.png)

![The same step after the second way: Roll Zero Offset 0.40, the button Zero by turning round again with Not started and the three green checks, and the result: Roll zero 0.40° kept (was 0.00°). The ground there tilts 0.8°. It is saved when the wizard ends.](./img/tractor-roll-zero-kept.png)

_In the app, with a test sender playing the tractor's receiver: turned round,
pointing 2.1° right, 8 cm to the side and 15 cm along from the first spot, then
the zero kept._

- The **rear** wheels go back on the marks: the front axle swings on its
  pivot, the rear one does not.
- A way is refused, with a message saying why, when the receiver is not RTK
  fixed or sends no roll, has no dual heading, moves or turns, goes silent for
  2 s, when the roll wanders (more than 0.3°) or there are fewer than 50 fixes.
  The second way is also refused when the turn or the spot is outside its
  limits; the first way is then kept, so there is no need to start again.
- With one antenna, a way is also refused when the last 3 m were not driven
  forwards onto the marks in the 2 minutes before the press, or were not
  straight, or the tractor turned after them (the IMU turned more than 2°).
- The second way must be measured within 30 minutes. A zero of more than 20°
  is not taken.
- **Cancel** stops it. Leaving the step stops it too, and so does another
  vehicle profile, or a change to Invert roll, the roll zero or the antenna's
  place. The zero then stays as it was.
- Every run with something measured goes in the
  [calibration history](/steering/calibration-history/).

## The spot in a top view

After the first way, a drawing under the spot's line shows where to stop. It is
the driver's own view: the tractor always points up, and the marks lie where
they are on the ground from there.

![The Tractor Roll Zero card twice, turned round after the first way. Left, off the spot: Turned 177.0° in green, a red cross at Rear axle from the first spot: 35 cm across (15 at most), 90 cm along (25 at most), and the top view with the tractor's four wheels and body in grey, the first way's rear wheel marks as orange dashed rectangles ahead and to the left, a small green zone with a ring in it, a red dot at the rear axle, Grid 1 m, and The marks: 88 cm ahead, 40 cm left. Right, on the spot: Turned 177.9°, a green tick at 6 cm across and 11 cm along, the dashed marks now green and under the rear wheels, the dot green inside the zone, and The marks: 12 cm behind, 5 cm right](./img/tractor-roll-zero-spot.png)

_In the app, with a test sender playing the tractor's receiver: left, still to
drive forwards and to the left; right, on the marks._

- **Grey:** the tractor, with its rear and front wheels and its body. The
  track, the wheelbase and the tyres are those in **Vehicle Configuration**.
- **Dashed rectangles:** where the rear wheels stood the first way. Orange
  while off the spot, green on it.
- **Dot:** the middle of the rear axle now, red off the spot and green on it.
  The **ring** is its first spot, and the **green zone** the room it has.
- **The marks: 88 cm ahead, 40 cm left:** the same in words, as seen from the
  seat.
- **Grid 1 m:** the size of the squares. Far from the spot the view zooms out,
  and the squares are 5 or 10 m.

The same view is on the wizard's step, on the **Tractor Roll Zero** card below
and, for an implement, on
[its own card](/implements/implement-gps/#zero-the-roll-without-level-ground).

**Why so close:** the ground's roll only cancels when the rear wheels stand on
the same ground, swapped. With 1.8 m between the rear wheels, 1 cm more height
under one of them puts 0.16° in the zero.

## From Roll Correction or Vehicle › Roll

The same zero by turning round also opens outside the steer wizard, on a
**Tractor Roll Zero** card:

- **Tools › Utilities › Roll Correction**: the row **No level ground**, under
  Zero Roll, with **Zero by turning round…**.
- **Vehicle Configuration › Roll**: **Zero by turning round…** under **Zero
  Now**.

![Left, Tools, Roll Correction: the roll gauge, Invert roll Off, Zero Roll, then the new row No level ground with Zero by turning round, and Roll Zero Offset 0.40°. Right, the Tractor Roll Zero card it opens: Not started, three green checks (RTK fixed, The antennas' heading ($PAOGI, a dual receiver), Standing still), the button Zero by turning round, the steps in short, Roll zero in use: 0.40°, and A zero found here is saved with the vehicle profile at once](./img/tractor-roll-zero-tools.png)

![Vehicle Configuration, Roll tab: Roll zero 0.397, then the buttons Zero Now, Zero by turning round and Remove Offset, Roll filter and Invert roll](./img/tractor-roll-zero-vehicle.png)

_In the app, with a test sender playing the tractor's receiver._

- The card has the same checks, turn bar, rear axle spot and top view as the
  wizard's step, and the same steps and limits. It has no dark screen behind it, so the
  map stays in sight while the tractor is turned round.
- A zero found on the card is **saved with the vehicle profile at once**; a
  message says if it could not be. The wizard's is still saved when the wizard
  ends.
- Keep the card open until both ways are measured: closing it stops the run.
  A run started in the steer wizard goes on there; the card only shows it.

## Zero Roll and Zero Now

**Zero Roll** (the steer wizard, Roll Correction) and **Zero Now** (Vehicle ›
Roll) take the zero from the roll of the last second, as the receiver or the
IMU sent it:

- They ask first, with the zero as it is and as it would be, and nothing changes
  until **Confirm**. **Remove Offset**, under
  Zero Now, asks too.
- While the tractor moves (0.5 km/h or more), and for a second after, the buttons are
  grey and read **Stop to zero the roll**. A question left open when the tractor drives
  off closes by itself, and the message says that the roll zero is not changed.
- Pressed twice, they give the same zero.
- With no roll heard in the last second, they are refused and nothing changes.
- **With two antennas, wait for RTK fixed.** Without it the receiver says 0°, whatever the
  tractor's roll. That 0 is no longer taken for level (_Next beta._)<!-- next-beta #906 -->. In the beta of
  1 January 2027 and before, it is.
- Each one goes in the [calibration history](/steering/calibration-history/).

The implement's GPS has its own
[roll zero by turning round](/implements/implement-gps/#zero-the-roll-without-level-ground),
in its card in Network IO.
