---
title: Pictures on the map
description: The implement drawn as the real machine, to scale and in its colour, the painted area with the look of the work, and the tractor in its maker's colour with the right wheels.
sidebar:
  order: 2
---

The official app draws the implement as a row of section bars. This fork
can draw the machine itself, to scale, at its hitch points, so you see on the
map where its parts really are.

![A Case-red tractor pulling the seed drill picture on a pass, with the passes already sown on its left drawn in the seeded texture](./img/map-seed-drill.jpg)

_In the simulator: the tractor in its maker's colour and the seed drill picture, with the passes already sown painted in the seeded texture._

All of this is the **Map drawings** extra on the
[Fork Extras page](/about/fork-extras/). It only changes the drawing: guidance,
sections and U-turns work the same with it on or off.

Every implement picture, every maker's colour, the wheels and the painted area
looks are shown in the [Picture gallery](/implements/picture-gallery/).

## The implement's picture

**Vehicle & Tool › Configure Tool… › Tool › Type › Picture on the map.** The
list shows the pictures that fit the tool type (front, rear, trailing, TBT):

![Tool Configuration, Type tab, all of it: Trailing chosen, Picture on the map set to the seed drill, Imported drawing set to the app's own picture, and Painted area set to Texture of the work](./img/tool-type-picture.png)

- Seed drill, semi-mounted (3 m, 19 rows); power harrow + seed drill (_Next beta._)<!-- next-beta #722 -->
- Front sprayer boom (8 m) + rear tank (600 L); sprayer on the rear 3-point
  hitch (_Next beta._)<!-- next-beta #722 -->
- Grain header (reel), and a maize header (a row unit every 75 cm)
- Manure spreader, one axle; fertiliser spreader, two discs
- Mower conditioner, centre pivot; disc mower, rear side-mounted; disc mower,
  front, and a triple mower (front + two rear) (_Next beta._)<!-- next-beta #722 -->
- Quick disc harrow with roller; disc harrow, 3-point or trailed; power
  harrow with packer roller (_Next beta._)<!-- next-beta #722 -->
- Roller, semi-mounted; subsoiler with packer roller (_Next beta._)<!-- next-beta #722 -->
- Reversible plough, mounted (2 to 7 bodies) or semi-mounted (5 to 12
  bodies); reversible disc plough (2 to 6 discs)
- Rotary rakes: one rotor, two rotors with centre or side delivery, four
  rotors; a finger-wheel rake (V); a tedder (_Next beta._)<!-- next-beta #722 -->
- Air seeders with the cart between or behind; precision planters, mounted with
  a front hopper or trailed

Each one says under the list where it sits and how it is drawn, for example
"On the rear 3-point hitch, a body every 40 cm or so of the tool width". The
picture takes its sizes from the tool's own measures, so check the hitch
lengths and the width first.

- **Reversible implements change side by themselves.** A reversible plough
  turns over as each U-turn starts, and a centre-pivot mower swings to the
  other side, from the pass and the way the last turn went. There is no
  setting for it. The painted strip follows them: the plough paints beside the
  tractor's middle, towards the land not ploughed yet, and the mower paints
  the strip it cuts. With **Map
  drawings** off, the strip is where the tool settings put it, as in the
  official app.
- With no picture for the tool and vehicle type, the map shows the section
  bars, as in the official app.
- **Imported drawing**, under the list: a picture you drew yourself, shown in
  place of the app's. See [Your own machine pictures](/implements/own-pictures/).

### Its colour

**Colour on the map** gives the picture a plain colour from a list, or any
colour you pick. The two pictures drawn from photos (the seed drill and the
front sprayer) keep their own colours. A combine's header left on the first
entry, **The combine's colour**, is drawn in the combine's colour (**Vehicle ›
Machine brand**).

## The look of the work

**Tool › Type › Painted area** sets how the worked area looks with a
picture:

- **Texture of the work**: the worked ground itself (sprayed, seeded, planted,
  ploughed, harrowed, rolled, mown, raked, fertiliser or manure spread; tedded
  and subsoiled (_Next beta._)<!-- next-beta #722 -->).
- **Coverage colour with the work's pattern**: the pattern of the work over the
  section colour.
- **Plain coverage colour**: the official look.

The pattern lies along the passes of the line in use.

- A screen with no graphics card keeps the plain colour.

## The tractor

On **Vehicle & Tool › Configure Vehicle… › Vehicle**:

![Vehicle Configuration, Vehicle tab, all of it: Machine brand set to Case IH with its colour, Wheels set to single wheels, the front and rear tyre sizes, Imported drawing set to the app's own picture, the cab roof at 1.75 by 1.65 m with its back edge 0.2 m ahead of the rear axle, then the hitch, wheelbase, track and antenna](./img/vehicle-brand-wheels.png)

- **Machine brand**: pick the maker from the list to draw the tractor or
  harvester in its colour, or pick any colour.
- **Wheels**: single wheels, or dual wheels at the front, the rear or both.
- **Tyres, as written on them**: type the sizes printed on the front and rear
  tyres (for example 540/65R38), and the wheels are drawn that size. On a
  combine, Front is the drive wheels and Rear the steering wheels; on an
  articulated tractor, each half's tyres.
- **Cab roof, 0 for the picture's own**: the roof's **Width**, **Length**
  and **Back edge ahead of the rear axle**. With a width and a length, the
  tractor is drawn with its roof at that size, the cab's base a little wider
  under it. 0 keeps the picture's own roof, which is about three quarters of
  the track wide whatever the tractor. A tractor only.
- **Imported drawing**: a picture you drew yourself, shown in place of the
  app's. See [Your own machine pictures](/implements/own-pictures/).

**Screen & Alerts › Display › Rolling Wheels** makes the tyres' tread move as
the wheels roll. Off, the tyres look the same, standing still, and the drive
tyres' lugs point the way they drive.

![The whole Screen & Alerts panel: Display with Rolling Wheels on, Guidance Bar, UI Size, Field Card Background at 50 %, VT & Web Cards, On-Screen Buttons and Alerts & Sounds](./img/screen-alerts.png)

The tractor's tail lights sit on its mudguards and light up as brake lights
when it slows down, and the 3-point links are drawn to the implement's pins.

The GPS antenna is drawn on the tractor, where **Configure
Vehicle… › Vehicle › Antenna** puts it: _Antenna pivot_ ahead of the rear axle
and _Antenna offset_ to the side. With **Dual GPS** on and the antenna set off
the centre line, the second one is drawn as far to the other side, as two
antennas side by side are usually mounted. The height is not drawn: the map is
the ground seen from above. On an articulated tractor, each antenna turns with
the half it is on.

![Close up of the Case-red tractor on the map with its cab roof drawn at 1.75 by 1.65 m and Dual GPS on: two small GPS antennas, black on grey plates, on the roof's edges, 0.75 m each side of the centre line](./img/map-gps-antennas.png)
