---
title: Field tools
description: Move a field drawn on a photo onto the ground, make a headland along the passes, see what is left to paint in an area or paint it by hand, draw a line with the whole field in view, and closing a field safely.
sidebar:
  order: 5
---

The first three tools are **Field tools** on the
[Fork Extras page](/about/fork-extras/). Switched off, they are hidden. A
headland already made along the passes stays the field's headland.

## Move the field instead

A field drawn on a satellite photo is often a metre or two off the ground.

1. Line the tractor up with the drawing using **GPS Offset Fix**. The red **0**
   between the arrows asks before it takes the offset off, so a finger that
   misses an arrow loses nothing.
2. Press **Move the field instead**.
3. Choose whether the tracks move too (**Move the tracks too**).

![The GPS Offset Fix panel: the N, S, E and W buttons, the offsets at 0, Move the tracks too set to On, and Move the field instead, greyed until there is an offset to move](./img/offset-fix-move-field.png)

The boundary, the obstacles (a tree stays a circle), the headland, the photo
and, if chosen, the tracks move by the opposite of the offset. The offset goes
back to 0 and the field is saved that way.

Flags, recorded paths and the worked area stay where the GPS put them.

The field is saved first: if it can't be saved, it is not moved. Moving is
refused while a path is being recorded, or while a field is being saved or
opened, and a message says why.

## Headland along the passes

**Field Builder › Headland › Along the Passes** makes a headland that is wide
where the passes end, for the U-turns, and narrow at the sides. Enter the
width at the ends and at the sides.

![Field Builder, Headland tab, Add Headland: Inset, Draw on Map, From Boundary, and at the end Along the Passes with Ends 22.5 m, Sides 7.5 m and the Along the Passes button](./img/field-builder-along-passes.png)

A headland made this way can't be edited point by point. With
[per implement](/implements/per-implement/) on, each implement is offered one
in whole passes of its width.

## Unpainted in an area

On the field data card, **Unpainted in an area** shows what is still to paint
inside an area you draw on the map: tap its corners, and double-tap the last
one to close it.

- Drawing a new area keeps the old one until **Finish**: Cancel, Escape, or
  Undo before three corners puts the old one back. **Close** clears it.
- It does not start while another drawing is on the map (an AB line, a
  boundary, a headland, a track edit, an obstacle): a message says to finish or
  cancel that one first.

### Paint or erase it by hand

The painting is not always what was done: a work switch that let go leaves a
strip unpainted, or a pass is painted with the implement lifted. The same panel
puts it right, without closing the field:

![A field on the map painted in green, with one strip in the middle left unpainted. A dashed outline as wide as the implement is over that strip. The Selected area panel says In the field 318 m², Unpainted 315 m² (99%), and has the buttons Draw again, Draw a strip, Mark painted, Erase paint and Close](./img/paint-strip-missed.png)

| Button           | What it does                                                                                                     |
| ---------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Draw a strip** | Two taps on the map, one at each end: a strip as wide as the implement. Made for a pass that was not painted.    |
| **Mark painted** | Paints the area selected, up to the field's boundary and not over its obstacles.                                 |
| **Erase paint**  | Takes the painting off the area selected, on the map and in the job. It asks first.                              |
| **Undo**         | Takes the last change back, and says which: _Undo: painted 315 m²_. It goes away once something else is painted. |

![The same strip after Mark painted: it is green as the rest, Unpainted says 0 m² (0%), and a new button says Undo: painted 315 m²](./img/paint-strip-marked.png)

- **Worked** and **Remaining** follow at once. Ground painted by hand does not
  count as work done now, so the job's pace and **Time left** are not thrown
  off by it.
- What is marked painted counts as worked for the U-turns and the way through
  the headland, and for the sections that go off over worked ground. So only
  mark what was really done.
- Areas under 0.1 ha are in m².

## Making a line

**The whole field while you draw.** With **Straight** or **Curve** under Draw on Map, or
**Bnd. Curve**, the map shows the whole field, north up and from above, in the part no
panel covers. Your own view comes back when the line is made or cancelled. In a field with
no boundary the view stays as it is.

![The screen after Draw a straight line: the whole field in its orange boundary fills the map, with the tractor small in the middle. The words Tap Point A are at the top, and under them the buttons A at Tractor, Undo, Finish and Cancel. The left and right bars are there, and nothing at the bottom](./img/draw-whole-field.jpg)

**The bars at the bottom make room.** While you tap the points they leave the screen, so the
field is larger and a finger lands nearer the place you mean. Only with the tractor standing
still (2 km/h or less), AutoSteer off and no section on. They come back at once when the
tractor drives, AutoSteer goes on or a section does, and when the line is made or cancelled.
The right bar, with AutoSteer and the sections, never goes.

**A curve's passes before you press Finish.** From the second point on, the map shows every
pass the curve would give, as thin yellow lines over the whole field. So you see if it is the
right curve before you make it:

![A curve being drawn with four taps, A to D: thin yellow lines beside it show all its passes, bent the same way, from edge to edge of the field. At the top, Tap points (4), Finish when done, and the buttons Undo, Finish and Cancel](./img/passes-before-finish.jpg)

- They change with each new point and each **Undo**. **Finish** or **Cancel** takes them away.
- With **Bnd. Curve** they show for the way round you chose, **A → B** or **B → A**, and
  change with it.
- They don't have your nudge, the tool offset, the line's zone or the bends round a Go around
  obstacle.
- A line you drive shows none.
- They go on to the field's edge, on the map, for AutoSteer and for the U-turns. Up to the
  beta of 30 December 2026 they can stop in the middle of the field when A or B is in a
  rounded corner.
- Where two bends leave no room for a pass there is none, as in AgOpenGPS.

**A straight line waits for Finish too.** Two taps put A and B on the map, and its passes show
beside it, as a curve's do:

![A straight line being drawn with two taps, A near the bottom of the field and B near the top: a yellow line joins them, and thin yellow lines beside it show all its passes, from edge to edge of the field. At the top, Tap to move B, or Finish, and the buttons Undo, Finish and Cancel](./img/straight-before-finish.jpg)

:::note[Next beta]
<!-- next-beta #902 -->

In the beta of 1 January 2027 the second tap makes a straight line at once, with no passes
shown before it, and there is no **Undo** or **Finish**.

:::

- **Another tap moves B.** **Undo** takes the last point back. Nothing is made until **Finish**.
- With A and B less than 1 m apart, **Finish** says "A and B must be at least 1 m apart", and
  you go on drawing.
- With no connection to AgOpenWeb, **Finish** says so and keeps what you drew, a curve too.
  Press it again once the connection is back.

**Points A and B, and the kinds of line:**

- **A at Tractor**, before the first tap, puts point A where the tractor is. The line then
  goes on as a driven one: drive to the other end and press **Set Point B**.
- A line drawn on the map is the edge between two passes. A driven line is where the
  tractor drives.
- **A and B stand where you put them**, on a drawn line and on a driven one. The line itself
  runs on straight past the boundary. A line made with an older version keeps its letters at
  its two ends until you make it again.
- **Curve** with two taps on the boundary follows it between them, the shorter way round,
  and runs straight on past both ends.
- **Whole Boundary** makes a curve round the whole boundary in one press, with no point to
  tap. It is in the Quick AB dialog, in the Field Builder and among the
  [quick buttons](/screen/screen-extras/#quick-buttons-on-the-bottom-bar).
- A line started in Quick AB or the Field Builder while another is being made cancels the
  first one.

![The whole field from above with a straight line made by two taps: a dashed purple line runs from below the field to above it, with the letter A and the letter B on it inside the boundary, and the passes in orange beside it](./img/line-letters.jpg)

_A line made with two taps, in the simulator. The dashed line is the one drawn, and A and B
are where the taps were._

**Field Builder › Tracks › ＋ Add** has the lines you drive too, and each kind has its own
picture, a pencil on the drawn ones:

![Field Builder, Tracks tab, Add Track, in three groups. By Driving: A+ Line, Drive AB, Curve. Draw on Map, with a pencil: Straight, Curve. From Boundary: Longest Edge, Whole Boundary, All Edges](./img/field-builder-add-track.png)

- This has no switch. **Not tried on a tractor yet.**
- The whole field in view, the room the bars make for it, the passes before Finish, the
  letters where you put them and the curve in one press are ideas from Derek, an installer
  ([credits](/about/credits/#ideas)).

## Choosing which lines to swap between

A field can have eight headland lines when you need only three of them. Hold one of the two
swap buttons on the right bar (next line, previous line) for a little over half a second, and
the list **Swap Lines** opens:

![The Swap Lines list beside the right bar: AB Main is In use, Headland North 1, East 1 and West are On, the other five headland lines are Off, and All On is at the bottom](./img/swap-lines.jpg)

- A line that is **Off** is left out by both swap buttons and by Auto Track. It stays on the
  map and keeps its tick in Tracks, and you can still pick it there.
- The line you are on says **In use** and can't be put Off.
- **All On** puts them all back. So does closing the field: nothing of this is saved.
- A short tap on a swap button still changes the line, now as you lift the finger.
- With no other line On, the tap changes nothing and says "No other line is on: hold the swap
  button for the list".
- With AutoSteer on the swap buttons are
  [locked](/screen/screen-extras/#buttons-locked-while-moving), so the list can't be opened.

This has no switch. It is an installer's idea, and the official app and AgOpenGPS don't have
it. **Not tried on a tablet or a tractor yet.**

## Sections in a bend

With the sections on automatic, each one looks ahead round the bend, for the boundary, the
headland and ground already worked, at its own speed: the outer end of a boom goes further than
its middle. Up to the beta of 30 December 2026 they look almost straight ahead, so in a tight
bend a wide boom's sections can open and shut too early or too late.

## Auto Track in a corner

**Auto Track**, on the right bar when more than one line is ticked in Tracks, chooses the line
for you while AutoSteer is off. It goes by the way the tractor points, as in AgOpenGPS:

- **Only a line you drive along counts**, in either direction: within 25° of the way the
  tractor points. Of those, it takes the one with a pass nearest the tractor.
- **Turned onto the next side of a headland**, that side's line is taken at once. It stays
  when you back into the corner.
- **Beside another line that goes the same way**, it changes once that line's pass has been
  1 m nearer for 2 m of driving.
- **Backing up without turning, or under 1 km/h**, never changes the line. Contour and
  AutoSteer on don't either.

The official release 26.8.1 takes the line nearest the tractor, also standing still or backing
up. Back into a corner there and it can give you the side you have just left.

This has no switch. **Not tried on a tractor yet.**

## A field that opens without its lines

If another program or a save is using the field's file as the field opens, AgOpenWeb tries
again for half a second. If it still can't read the lines, it says "The field's lines could
not be read. They are still in its file: close the field and open it again.", and never saves
over them.

**The beta of 29 December 2026, on Windows, did not do this:** a field with a headland could
open with no lines, and closing it then deleted them from its file. It happened in simulated
jobs. Do not use that beta on Windows. If a field opens without its lines in it, copy the
field's folder before you close the field. Then close AgOpenWeb and put `field.geojson` back
from the copy.

## Closing a field

- Closing a field also stops a recorded path that is being driven or
  recorded.
- With no field open, the section buttons, their hotkeys and the work switch do
  nothing, so no section can come on with no buttons on the screen to turn it
  off.
