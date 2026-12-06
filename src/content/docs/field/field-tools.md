---
title: Field tools
description: Move a field drawn on a photo onto the ground, make a headland along the passes, see what is left to paint in an area, and closing a field safely.
sidebar:
  order: 5
---

The first three tools are **Field tools** on the
[Fork Extras page](/about/fork-extras/). Switched off, they are hidden. A
headland already made along the passes stays the field's headland.

## Move the field instead

A field drawn on a satellite photo is often a metre or two off the ground.

1. Line the tractor up with the drawing using **GPS Offset Fix**.
2. Press **Move the field instead**.
3. Choose whether the tracks move too (**Move the tracks too**).

![The GPS Offset Fix panel: the N, S, E and W buttons, the offsets at 0, Move the tracks too set to On, and Move the field instead, greyed until there is an offset to move](./img/offset-fix-move-field.png)

The boundary, the obstacles (a tree stays a circle), the headland, the photo
and, if chosen, the tracks move by the opposite of the offset. The offset goes
back to 0 and the field is saved that way.

Flags, recorded paths and the worked area stay where the GPS put them.

The field is saved first: if it can't be saved, it is not moved. Moving is
refused while a path is being recorded, or while a field is being saved or
opened, and a message says why. (_Next beta._)<!-- next-beta #599 -->

## Headland along the passes

**Field Builder › Headland › Along the Passes** makes a headland that is wide
where the passes end, for the U-turns, and narrow at the sides. Enter the
width at the ends and at the sides.

![Field Builder, Headland tab, Add Headland: Inset, Draw on Map, From Boundary, and at the end Along the Passes with Ends 9 m, Sides 3 m and the Along the Passes button](./img/field-builder-along-passes.png)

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

(_Next beta._)<!-- next-beta #583 -->

## Closing a field

- Closing a field also stops a recorded path that is being driven or
  recorded.
- With no field open, the section buttons, their hotkeys and the work switch do
  nothing, so no section can come on with no buttons on the screen to turn it
  off.
