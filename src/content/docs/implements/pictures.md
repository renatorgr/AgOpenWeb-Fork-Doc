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

- Seed drill, semi-mounted (3 m, 19 rows); power harrow + seed drill
- Front sprayer boom (8 m) + rear tank (600 L); sprayer on the rear 3-point
  hitch
- Grain header (reel), and a maize header (a row unit every 75 cm)
- Manure spreader, one axle; fertiliser spreader, two discs
- Mower conditioner, centre pivot; disc mower, rear side-mounted; disc mower,
  front, and a triple mower (front + two rear)
- Quick disc harrow with roller; disc harrow, 3-point or trailed; power
  harrow with packer roller
- Roller, semi-mounted; subsoiler with packer roller
- Reversible plough, mounted (2 to 7 bodies) or semi-mounted (5 to 12
  bodies); reversible disc plough (2 to 6 discs)
- Rotary rakes: one rotor, two rotors with centre or side delivery, four
  rotors; a finger-wheel rake (V); a tedder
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
- A tool profile made with **New** in the Vehicle & Tool profile list starts
  with **Sections only** and no imported drawing, so pick its picture, or
  [choose the implement first](#a-new-tool-by-its-implement). Its other
  measures are copied from the tool in use, and the line at the bottom says of
  which tool: check its width, offset and
  overlap.
- **Imported drawing**, under the list: a picture you drew yourself, shown in
  place of the app's. See [Your own machine pictures](/implements/own-pictures/).

### The sections over the picture

The sections show as a strip across the picture, where it works, in the colours
of the section buttons. Zoomed in, it is as thin as the picture asks.

**Over a sprayer** the strip is always at least 10 pixels deep on the screen, so
with a wide boom all in view you still see which sections are on.

![A tractor with a 32 m sprayer on its rear links, seen from above with the whole boom in view. The strip over the boom has eight sections: the second and the seventh are red, the others yellow, the same as the section buttons at the bottom](./img/sections-over-picture.png)

_In the simulator: 8 sections of 4 m, two of them off._

**Over any other implement** it is thin, at least 4 pixels, and has no black
outline until it is 8 pixels deep, so you see the machine under it.

![Three machines seen from above at work, each with a thin strip of nine sections across it, yellow for on and red for off: a triple mower, a rake with four rotors and a manure spreader. The machines show above and below the strip](./img/sections-over-others.png)

_In the simulator: 9 sections, three of them off._

### The parts that turn

While the implement works, its turning parts turn on the map: the rotors of the
rakes and the tedder, the mowers' discs, the power harrow's rotors, the discs of
the fertiliser spreader, the beaters of the manure spreader, the rollers, the
finger wheels and the reel of the grain header.

![A tedder behind a tractor, seen from above at three moments, 0.2 seconds apart: the arms of its six rotors have turned a little more in each](./img/parts-turn.png)

_In the simulator, 0.2 s between one picture and the next._

- They turn only with a section on and the tractor moving. Lifted or standing
  still, they stop: so you see at a glance if the implement is working.
- They turn slower than the real ones, so that you can see them turn.
- Off with **Screen & Alerts › Display › [Moving Parts](#the-tractor)**, which stops the
  tyres too.

### A new tool by its implement

On the tool side of **Vehicle & Tool**, above the name box, the list **New
tool: choose the implement…** names a new tool for you:

![The Vehicle & Tool card. On the tool side, the button reads Create and Configure…, the list under it is on Manure spreader, one axle, and the name box below reads Manure spreader. At the bottom: Change the name if you like, then New, or Create and Configure](./img/new-tool-by-implement.png)

1. Choose the implement. Its name goes in the name box: change it if you like.
   A name a tool has already gets a number (**Manure spreader 2**), and a name
   you typed before choosing is kept. Put the list back on its first row and the
   implement's name goes away again.
2. Press **Create and Configure…**: with an implement chosen, that is what
   **Configure Tool…** reads. The profile is made with that implement's picture
   on the map and its tool type (Front Fixed, Rear Fixed, TBT or Trailing), and
   its own page opens. **New** makes the same profile and stays on this card.
3. Set its width, sections and hitch on that page. It starts with the app's
   first values: offset 0, overlap 0 and one section of 1 m. Nothing comes from
   the tool in use.

- The list has only what fits the vehicle in use: a combine gets its two
  headers.
- With nothing chosen, **New** makes a copy of the tool in use, without its
  picture.
- **Reset**, under Tool, puts every setting of the Default tool profile back to
  its first value. In the official app, up
  to release 26.8.1, the zones, the switches and the section widths of the last tool stay in it.
- It is not there with **Map drawings** off, or with New, Rename and Delete of
  profiles locked by the [installer lock](/about/installer-lock/).
- An installer's idea. The official app has no implement pictures to choose
  from.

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
  and subsoiled).
- **Coverage colour with the work's pattern**: the pattern of the work over the
  section colour.
- **Plain coverage colour**: the official look. Ground painted twice is darker in it,
  as in AgOpenGPS; the other two looks do not show that.
  On a large field, up to the beta of 30 December 2026, passes that lap by a centimetre or
  two can show a dark strip along the seam; now they do not.
  (_Next beta._)<!-- next-beta #850 -->

![A field seen from above in the plain coverage colour: the tractor and its seed drill went round in a loop, and where the drill came back over its own strip the light green is a darker, even green](./img/painted-twice.png)

_In the simulator: a loop driven back over its own strip, in the plain coverage
colour._

**The pattern goes the way the implement went**: in a curve, in a U-turn and on
the headland it turns with it.

![Four passes of a rake seen from above, on a curve: the green windrow in the middle of each pass bends with the curve and with the end of the U-turn at the top](./img/pattern-follows-implement.png)

_In the simulator: a rake on a curved line, with the ends of its U-turns at the
top._

- A job begun before this keeps the straight pattern. Once you work on it again, the
  ground painted before shows only the work's colour, with no pattern.
- Ground [painted by hand](/field/field-tools/#paint-or-erase-it-by-hand) has only
  the colour too.
- Zoomed out until a pass is only a few pixels wide, the map shows the colour with no
  pattern.
- A screen with no graphics card keeps the plain colour.

### Which way each pass was driven

:::note[Next beta]
<!-- next-beta #894 -->

Not in the beta of 30 December 2026 yet. It comes from the official app.

:::

**Screen & Alerts › Display › Direction Markers**, off at first, draws a small triangle on
each painted pass, pointing the way it was driven, as AgOpenGPS does.

![Three painted passes seen from above with the tractor and its seed drill on the fourth. Each painted pass has a small triangle: the first and the third point down, the one between them points up](./img/direction-markers.png)

_In the simulator: three passes, driven down, up and down._

- The first is 20 m after the pass begins, then one every 60 m.
- A pass painted while backing up has them pointing backwards.
- They are kept with the job. Ground painted before this has none.
- In this fork, [Erase paint](/field/field-tools/#paint-or-erase-it-by-hand) takes them off
  that ground too.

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

**Screen & Alerts › Display › Moving Parts** makes the tyres' tread move as
the wheels roll. Off, the tyres look the same, standing still, and the drive
tyres' lugs point the way they drive. It also stops [the implement's parts that
turn](#the-parts-that-turn).

![The whole Screen & Alerts panel: Display with Moving Parts and Lock Buttons While Moving on and Direction Markers off, Guidance Bar, UI Size, Field Card Background at 50 %, VT & Web Cards, On-Screen Buttons and Alerts & Sounds](./img/screen-alerts.png)

The tractor's tail lights sit on its mudguards and light up as brake lights
when it slows down, and the 3-point links are drawn to the implement's pins.

The GPS antenna is drawn on the tractor, where **Configure
Vehicle… › Vehicle › Antenna** puts it: _Antenna pivot_ ahead of the rear axle
and _Antenna offset_ to the side. With **Dual GPS** on and the antenna set off
the centre line, the second one is drawn as far to the other side, as two
antennas side by side are usually mounted. The height is not drawn: the map is
the ground seen from above. On an articulated tractor, each antenna turns with
the half it is on. With **Map drawings** off it is a cyan dot of one size, as in the
official app.

![Close up of the Case-red tractor on the map with its cab roof drawn at 1.75 by 1.65 m and Dual GPS on: two small GPS antennas, black on grey plates, on the roof's edges, 0.75 m each side of the centre line](./img/map-gps-antennas.png)
