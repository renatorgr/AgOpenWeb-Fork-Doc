---
title: The screen
description: Hide the bar buttons you never use, fold the camera buttons away, the field card beside the buttons, a Rate and a ground left that count what is really worked, km/h, and the web cards.
sidebar:
  order: 2
---

Each of these is an extra on the [Fork Extras page](/about/fork-extras/), and
can be switched off there for the official screen.

## Hide the buttons you never use

**File / Application Menu › Bar Buttons** lists the buttons of the map's bars.
Hide the ones you never use (tram lines, say).

![The whole Bar Buttons page, scrolled to the end: each button of the bottom, right and left bars with its icon and a Shown button to hide it](./img/bar-buttons-page.png)

- AutoSteer, the section buttons, the U-turn button and the File / Application
  Menu always show.
- The choice is kept on this computer, for every screen.

Fork Extras: **Buttons hidden on the Bar Buttons page**.

## Camera buttons folded away

Only zoom **−** and **+** show, with an eye between them. The eye shows the
tilt and view mode buttons for 10 seconds after the last press. While the map
is moved by hand they stay, so the view mode button brings it back to the
tractor. The roll gauge sits lower, in the room freed.

Fork Extras: **Tilt and view buttons folded away until asked for**.

## The SIM button

With the simulator off there is no SIM button on the map: open the simulator
from **File / Application Menu › Simulator**. With it on and its bar closed,
SIM shows, so a simulator left running is always seen.

Fork Extras: **SIM button on the map only while the simulator is on**.

## The field data card

The card that opens from the field line in the top bar (Total, Worked,
Remaining… Reset trip):

- **Opens beside the buttons on the right**, under the U-turn arrow, not over
  the map ahead of the tractor. The U-turn arrow and its distance stay in
  sight. With a big UI size or a short screen, the roll gauge and the zoom
  buttons move under it while it is open.
- **Rate counts the sections that are on**: the speed times the width of the
  sections on, so it reads 0 with every section off and half with half the
  boom on. The official Rate is the whole implement, even with nothing being
  worked.
- **Ground left and time left**: Remaining is the ground inside the field still
  to paint, and Time left is that ground at the job's own pace, shown in a Pace
  row. The official Remaining is the boundary less the area worked, and its
  time left is at the speed times the whole implement.

Fork Extras: **Field card beside the buttons**, **Rate counts the sections
on**, **Ground left and time left**.

## Line nudges told

Every nudge of the line, and its reset, is told on the screen with the pass
after it, for example "Line nudged 20 cm right: now 120 cm>", and written to
the log. A line chosen that opens already nudged is told too, so a line that
runs beside its passes all day is seen at once (_Next beta._)<!-- next-beta #479 -->.

## Resume Job shows the work type

Each job in **Resume Job** shows its work type (spraying, seeding…) under its
status, as picked or typed at **New Job**. A job started without one says _No
work type_ (_Next beta._)<!-- next-beta #469 -->.

## Speeds in km/h

Speeds, and the messages that mention one, read **km/h** as they did before
the official app changed them to "kph". Their translations still apply.

Fork Extras: **Speeds in km/h**.

## The diagnostics line

A line under the status bar: this screen's frame rate (**FPS**), the time to
the host and back (**LINK**), and the time from a GPS fix to the steering
command sent (**CTRL**). Off at first, as in the official app, where it shows
only with a `.show_dev_overlay` file in the AgOpenWeb folder (that still
works).

Fork Extras: **Diagnostics line (FPS, LINK, CTRL)**.

## Web cards

The official app has the web cards built in but switched off. This fork runs
them: the modules' own web pages (sprayer, seed drill, steer module) open in
cards beside the map.

- **⚙ › Search the network** finds the modules' pages: first the ones that
  announce themselves (mDNS), then by asking each address on the local
  network. A module found is asked for its own name, so it is listed by name.
- Each card has a zoom button, and its header buttons are big enough to hit in
  a moving cab.

Fork Extras: **Web cards**.

## Long curves on an older PC

With a boundary curve and its extra guidelines, the map drew 7 frames a second
on an older PC, and the screen froze. Long lines are now drawn with only the
points that show, and a guideline that doesn't enter the field is not drawn.
This has no switch.
