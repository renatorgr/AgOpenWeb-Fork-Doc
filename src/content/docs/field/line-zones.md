---
title: A zone for each line
description: A field worked with several lines can have its map divided. Each line's passes show only in the part of the field that line is worked in.
sidebar:
  order: 7
---

A field with a curve for each slope, or an AB line for each block, has several
lines. In the official app, the passes of the line in use are drawn across the
whole field, also over the blocks that are worked with another line. In this fork
each line can have a **zone**, the part of the field it is worked in, and its
passes are drawn only there. The official app has nothing like it.

![The map of a made-up field with three lines, each in its own zone. In the middle, the line in use: the pass followed in pink and the passes beside it in green, all inside a purple dashed edge. To the west and to the east, the zones of the other two lines, with a white dashed edge and their lines and passes faint](./img/line-zones-map.png)

## Give a line its zone

1. Open **AB line button › Tracks**, and tap the line in the list.
2. Tap the **Zone** button, after **Activate**. A box opens under the list.
3. Tap **On**. It starts at 2 passes left, 2 passes right and 30 m past the ends.
4. Set **Passes left** and **Passes right**, as seen from A to B, and **Past the
   ends**, in steps of 10 m. The line below says the same in metres.

![The AB Line Tracks window with three lines. The Zone button is pressed, and the box under the list, Zone of Middle block, is On with 4 passes left, 5 passes right and 20 m past the ends. Below: From 30.0 m left to 37.5 m right of the line, 20 m past its ends](./img/line-zones-window.png)

The zone is kept in the field, with its line. It is ground, not a number of
passes: with a wider or a narrower implement it stays on the same ground, and
the box shows it in passes of that implement.

Only an AB line or an open curve can have a zone. A closed lap, a pivot, a line
that follows the boundary and a recorded path cannot.

## What changes on the map

- **The line in use:** its passes are drawn only in its zone, inside a dashed
  edge. The green passes beside the one followed show with **Extra Guides** on in
  **Screen & Alerts**, as in the official app.
- **The other lines with a zone:** a pale area, with the line and its passes
  faint.
- **The pass shown with AutoSteer off** is always one of the zone's passes.
- **Auto Track** picks the line whose zone the tractor is in. Where two zones
  overlap, it picks the nearer line that
  [the tractor drives along](/field/field-tools/#auto-track-in-a-corner).

## What does not change

- **The line AutoSteer follows is always drawn whole**, wherever the tractor is.
- **A zone is not a fence.** Its edge stops no pass and makes no U-turn: those
  still go by the field's boundary and headland.
- **A line without a zone** is drawn across the whole field, as before.

To have every line's passes everywhere again, switch off **A zone for each
line** on the [Fork Extras page](/about/fork-extras/). The zones already set are
kept for when it is switched on again.
