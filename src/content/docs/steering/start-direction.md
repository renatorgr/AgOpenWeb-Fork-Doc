---
title: Forwards or reverse at the start
description: With one antenna, the app knows whether the tractor drives off forwards or backs out, from where it was parked, from the first bend and from the way driven. With two, the same steps in while the heading between them is missing.
sidebar:
  order: 5
---

This is mostly for tractors with **one antenna**. With two, it helps only while
the heading between them is missing: see
[With two antennas](#with-two-antennas). One antenna only tells which way it
moves, not which way the tractor points. So the official app takes the first
movement after a start as forwards. A tractor that backs out of the shed first
is then drawn the wrong way round, with forwards and reverse swapped.

An IMU does not help here: a BNO085 or a TM171 starts its heading from a new
zero each time it gets power.

![Drawing, top view of a tractor that backs out of a shed. Left, off: on the map it is drawn the wrong way round, as if it had driven off forwards. Right, on: it is drawn the right way round, and in reverse, from the first metre.](./img/extra-start-direction.svg)

_Drawing, not to scale: backing out of the shed first, without and with the
extra._

The idea is from Derek, an installer ([credits](/about/credits/#ideas)).

:::caution[New]
Tried only with a pretend tractor so far, not on a real one. Look at the tractor
on the map before you switch AutoSteer on.
:::

## How the app knows

It uses three things, and needs no new part and no new firmware:

1. **Where the tractor was parked.** When the tractor stands still for 2 s, the
   app keeps its place and, if it is sure of it, its heading. At the next start on the same spot
   (within 1 m with RTK fixed, 3 m without), it uses that heading at once.
2. **The first bend.** With the wheels turned to the right, the nose turns right
   when driving forwards, and left in reverse. The app checks this once the
   wheels are 10° or more to one side and the tractor has turned 20°.
3. **The way driven.** Nobody backs up 100 m at over 7 km/h. If the app reads
   reverse all that way, it turns the heading round.

![Drawing, top view of the first bend with the wheels turned to the right. Left, driving forwards, the nose turns right. Right, in reverse, the nose turns left.](./img/extra-first-bend.svg)

_Drawing, not to scale: the same wheels, and the nose goes the other way._

The bend needs the wheel angle from the steer module, with **Invert WAS** set
right. Only the side counts, so a wheel angle that is a few degrees out does no
harm.

## What the screen says

| Message                                                                   | What it means                                                                                                      |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Heading kept from where the tractor was parked. Turned round since?…**  | The kept heading is in use. If the tractor was turned round with the app off, tap it on the map (Reset Direction). |
| **Heading turned round: the first bend showed the tractor is reversing.** | The heading was wrong and is now right. It can also say **going forwards**.                                        |
| **Heading turned round: 100 m driven at over 7 km/h read as reversing.**  | The same, from the way driven. If it adds **check Invert WAS**, the bend had said the opposite.                    |
| **The heading looks the wrong way round (forwards and reverse swapped)…** | Found with AutoSteer on. Switch AutoSteer off: only then is the heading turned round.                              |
| **Heading left as it is: 100 m driven at over 7 km/h say it is right…**   | The bend said the heading was wrong, the way driven says it is right. Check **Invert WAS**.                        |

The heading is **never turned round while AutoSteer steers**.

## With two antennas

With **Dual GPS** on, the receiver gives the heading between its two antennas,
and the app uses it at every position. Forwards or reverse is then known from
the first 25 cm, and nothing on this page has to act.

That heading can stop for a while: the receiver is still starting up, trees
cover one antenna, or the second antenna's cable is loose or unplugged. The app
then steers as with one antenna, and says so: _Dual GPS is on, but the receiver
isn't sending a dual-antenna heading_. In that time:

- **The last heading goes on.** If the heading stops while the tractor backs up,
  the tractor stays the right way round on the map. Without this, the app starts
  again from nothing and takes the next movement as forwards. It works when no
  more than 2 s pass between the last position with that heading and the first
  one without it. It is a bug fix, so it has no switch. The official app has it
  too, from the version after 26.8.1.
- **The heading where the tractor was parked** is kept with two antennas too. So
  the tractor can back out of the shed before the receiver gives its heading.
- **The first bend and the 100 m** check the heading as with one antenna, also
  with the second antenna unplugged and **Dual GPS** left on. They do not check
  a last heading that went on from the antennas.

When the heading between the antennas comes back, the app uses it at once.

## What it cannot know

- **Moved with the app off, and parked on the same spot the other way round.**
  It starts the wrong way round, until the first bend, the 100 m or a tap on the
  tractor. Parked anywhere else, the kept heading is not used.
- **One tablet in two tractors.** The kept heading is used only with the vehicle profile it
  was kept with. Up to the beta of 30 December 2026 another tractor on the same spot was given
  the first one's heading.
- **No steer module.** There is no wheel angle, so no bend check: the parked
  place and the 100 m still work.
- **Two antennas, and the tractor turned round by hand while their heading is
  missing**, with no IMU. The last heading that went on is then wrong, until the
  antennas' heading is back or you tap the tractor.

## When it does nothing

- With two antennas, while the receiver sends the heading between them.
- With reverse detection off.
- On the simulator.
- With **Forwards or reverse known at the start (one antenna)** switched off on
  the [Fork Extras page](/about/fork-extras/). It is on at first.

The steer module has a direction of its own, for a Keya without a WAS and for a
wheel IMU: see
[Where the wheel angle comes from](/modules/wheel-angle/).
