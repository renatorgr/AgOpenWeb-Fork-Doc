---
title: Drill GPS test results
description: What the second GPS on a trailed seed drill measured while sowing - where the antennas are, how far the drill ran from AgOpenWeb's model on side slopes, and what moving the tractor's line would have done.
sidebar:
  order: 7
---

Results from a 3 m trailed no-till seed drill with its own GPS, set up as on
[A GPS on a trailed implement](/implements/implement-gps/). Two days of sowing
so far, on sloping fields.

- **Without**: what was measured, the drill's real place against where
  AgOpenWeb's trailer model puts it.
- **With line shift**: the same day replayed on a computer with the rule the
  app uses for **Move the line so the implement stays on it**, and a model of
  the tractor and the drill following the moved line. It has not been driven
  on a tractor yet.

## The two days at a glance

|                                       | 3 Dec 2026                        | 5 Dec 2026                 |
| ------------------------------------- | --------------------------------- | -------------------------- |
| Sowing measured                       | 72 min, 7.9 km of straight passes | 7 min, 890 m on two passes |
| Slide for each degree of side slope   | 0.8 cm downhill                   | 1.0 cm downhill            |
| **Without (as sown)**                 |                                   |                            |
| Drill's average offset from the model | 3.8 cm left                       | 1.2 cm left                |
| More than 5 cm off                    | 45.5 % of the time                | 14.3 % of the time         |
| More than 10 cm off                   | 10.0 % of the time                | 5 readings in 4,105        |
| **With line shift (replayed)**        |                                   |                            |
| Drill's average offset from the model | 0.4 cm left                       | 0.1 cm left                |
| More than 5 cm off                    | 15.1 % of the time                | 4.3 % of the time          |
| More than 10 cm off                   | 3.7 % of the time                 | none                       |

Only straight passes count, with AutoSteer on, both receivers RTK fixed and
the drill in work. Both days use the tractor's roll zero found from the field
(about −1.1°, see [below](#the-tractors-roll-zero)).

## Where the antennas are

![Top view to scale of the tractor and the trailed seed drill. The tractor's two antennas are on the cab roof, 1.50 m apart, 2.80 m high and 0.87 m ahead of the rear axle. The drawbar pin is 1.70 m behind the rear axle. The drill's working line is 2.55 m behind the pin and its wheels 1.60 m further back, so the trailing hitch is 4.15 m. The drill's two antennas are on its handrail, 2.44 m apart and 2.14 m high, about 3.7 m behind the pin. Below, the settings used that day in Vehicle, Tool and Implement GPS.](./img/drill-gps/antennas.png)

_The measures used for sowing on 3 December. Not measured yet: the drill
antennas' distance behind the pin (about 3.7 m, worked out from the logs)._

## 3 December: 72 minutes of sowing

![Chart for 3 December. Two drawings, top view: without the shift the drill slides downhill beside the pass; with the shift the tractor runs a little uphill and the drill works on the pass. The drill's average offset goes from 3.8 cm to 0.4 cm, and the time more than 10 cm off from 10.0 % to 3.7 %. A line chart of the drill's offset by the tractor's roll: without the shift from −9.0 cm at −6° to about 0 at +6°; with the shift between −1.7 and +1.1 cm all along.](./img/drill-gps/offsets-3-dec.png)

- The steeper the side slope, the further the drill slid downhill: about
  0.8 cm for each degree of the tractor's roll.
- On level ground the drill still read about 3.5 cm left of the model. That
  part is probably a measuring offset, still being checked.
- Replayed with the line shift, the drill was more than 10 cm off 3.7 % of
  the time instead of 10.0 %.

## 5 December: a short second test

![Chart for 5 December, seven minutes of sowing. The drill's average offset goes from 1.2 cm to 0.1 cm, and the time more than 5 cm off from 14.3 % to 4.3 %. Going out, with the right side 1.0° lower, the drill ran on the model's line; coming back, with the left side 1.8° lower, it ran 3.1 cm left of it. A line chart by the tractor's roll: without the shift from −4.5 cm at −4° to +1.7 cm at +3°; with the shift between −1.4 and +0.9 cm.](./img/drill-gps/offsets-5-dec.png)

- The drill slid to the lower side both ways, about 1 cm for each degree.
- On level ground it read about 1 cm left of the model (3.5 cm on 3 Dec).
- Seven minutes on two passes is a first look, not a result.

## Other things the logs showed

### In the U-turns

The real drill ran **inside** the model's path in the turns: on the morning
of 3 Dec, 8 turns, 1 to 21 cm on average, up to 47 cm; over the afternoon's
turns 8 cm on average. The trailing hitch length that fits the drill's own
heading best is 4.1 to 4.5 m; 4.15 m was set.

### The largest angle

On 3 Dec, manoeuvring with AutoSteer off, the drill stood at 85° to the
tractor; on 5 Dec,
getting out of the mud, 94°. Past 90° the model folded the wrong way while the
real drill did not. **Tool › Hitch › Largest angle to the tractor** stops the
model at the angle where the drawbar touches the tyre: keep it at 0 (no limit)
until that angle is measured on the tractor. Since then a bug report also
carries the implement's log and the largest angle of the job.

### The work sensor

The sensor on the drill's wheel, on the board's **WORK** input, read
"lifted" for short moments while sowing: on the afternoon of 3 Dec about 19
times a minute, almost all under 1 s; on 5 Dec mostly in soft ground near
where the tractor got stuck. Each one turned the section off and left a gap
on the map. The app does not filter it: the sensor is being adjusted.

### The tractor's roll zero

The roll zero matters: 0.4° wrong is 2 cm at a 2.80 m high antenna, on
alternate sides each pass. It can be found from the field, without level
ground: on neighbouring passes driven opposite ways over the same ground, the
roll read one way and the other way, half added together, is the zero's
error. For this tractor that gives about −1.1° on both days. The −1.5° set
on a garage floor that day was 0.4° off: that floor is probably not level.

A quick check on any flat place: park, read the roll, turn round onto the
same spot. With the right zero the two readings are equal and of opposite
sign; otherwise half their sum is what to add to the zero.

### The log itself

The first day's log showed two gaps, both fixed in the fork: the log stopped
for about a minute each time the RTK corrections dropped, and the pass and
cross-track columns were empty.

## Still open

- The fixed offset on level ground, 3.5 cm on 3 Dec and 1 cm on 5 Dec, is not
  explained yet. To check: the drill's roll zero on level ground, the disc
  rows' centre against the drill's antenna 1 (1.17 m) and the pin to the
  antennas with a tape, then a straight pass both ways on flat ground (the
  card should read about 0).
- The line shift has not been driven on a tractor.
- Sections and the painted area still follow the model.
