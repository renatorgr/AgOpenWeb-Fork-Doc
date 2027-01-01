---
title: Tram passes on the map
description: Every Nth pass drawn in orange, the one the sprayer's tyres will follow, so the drill driver knows which pass leaves the tram tracks.
sidebar:
  order: 6
---

The official app's tram lines come from AgOpenGPS and take some setting up.
Most machine makers do it a simpler way: they mark every Nth pass, the one the
sprayer's tyres will follow later. A 3 m drill and a
24 m sprayer make one pass in 8. This fork can draw those passes on the map.

**Tool Configuration › Tram › Highlight tram passes**. It is **off at first**,
and it is a setting of the tool profile, not a Fork Extra.

![The Tram tab of Tool Configuration: Tram width 30 m, Tram lights On, Swap outer / inner Off, First tram pass 1, then Highlight tram passes On, First highlighted pass 3, the button Use the pass shown, and the line One pass in 4: tram width 30.0 m ÷ pass width 7.50 m. Highlighted: 3R, 7R, 11R … 2L, 6L …](./img/tram-passes-setting.png)

- **One pass in N**: N is the **Tram width** divided by the pass width (the
  implement's width less its overlap), rounded. The line under the button says
  the sum and which passes are highlighted.
- If the tram width is not a whole number of passes, the line says so: the
  highlighted passes drift off the tram tracks across the field.
- **First highlighted pass** is one pass that is a tram pass, counted as the
  pass label counts on the right of the line: 1 is **1R**. From it, every Nth
  pass on both sides is highlighted.
- **Use the pass shown** makes the pass you are on now a highlighted pass:
  drive onto the pass where the tram tracks start and press it.
- This is not **First tram pass** above it, which counts in sprayer passes for
  the tram lines.

![The map with a 7.5 m drill on pass 19R: an orange glow under its guidance line, Tram pass in orange beside the pass label 19R, and the next highlighted passes as orange lines 30 m to the left and to the right](./img/tram-passes-map.png)

_In the simulator: tram width 30 m and a 7.5 m drill, so one pass in 4._

- On the map the highlighted passes are **orange lines**, up to three tram
  widths either side of the pass you are on.
- On a highlighted pass the guidance line has an **orange glow**, and the pass
  label says **Tram pass**.
- It only draws: the tram lines, the tram lights, the sections and the
  steering work as before.
- The official app has nothing like it.
- The idea is from Derek, an installer ([credits](/about/credits/#ideas)).

## From the map, in one tap

The quick button **Tram pass here** does what **Use the pass shown** does,
without leaving the map. Put it on the bottom bar in **File / Application Menu ›
Bar Buttons › Quick buttons on the bottom bar**: it is off at first (see
[Quick buttons](/screen/screen-extras/#quick-buttons-on-the-bottom-bar)).

![The lower part of the map after a tap on Tram pass here, the last button of the bottom bar, a green arrow on an orange line: the tractor stands on a pass with an orange glow, the other highlighted passes are orange lines left and right, and the message says Tram pass: 19R, one pass in 4](./img/tram-pass-here.png)

- One tap makes the pass you are on a highlighted pass, and the others move
  with it. A message says which pass it was, such as **Tram pass: 19R, one pass
  in 4**.
- If the highlighting was off, it goes on.
- It is saved in the tool profile at once.
- With AutoSteer on it is [locked](/screen/screen-extras/#buttons-locked-while-moving).
- With no line chosen, or a tram width of less than two passes, nothing
  changes and the message says why.
