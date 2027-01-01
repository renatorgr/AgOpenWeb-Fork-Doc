---
title: The screen
description: Hide the bar buttons you never use, fold the camera buttons away, the field card beside the buttons, a Rate and a ground left that count what is really worked, km/h, a calmer light bar number, how far the RTK base is, the tablet's battery, a brightness that follows the light, all the settings on one page to search and share, and the web cards.
sidebar:
  order: 2
---

Each of these is an extra on the [Fork Extras page](/about/fork-extras/), and
can be switched off there for the official screen.

## Hide the buttons you never use

**File / Application Menu › Bar Buttons** lists the buttons of the map's bars.
Hide the ones you never use (tram lines, say).

![The whole Bar Buttons page, scrolled to the end: first the quick buttons, then each button of the bottom, right and left bars with its icon and a Shown button to hide it](./img/bar-buttons-page.png)

- AutoSteer, the section buttons, the U-turn button and the File / Application
  Menu always show.
- The choice is kept on this computer, for every screen.

Fork Extras: **Buttons hidden on the Bar Buttons page**.

## Quick buttons on the bottom bar

The Bar Buttons page starts with **Quick buttons on the bottom bar**: up to
five of the Quick AB dialog's buttons, put on the bottom bar so a new line is
one tap away instead of three.

![The top of the Bar Buttons page: Quick buttons on the bottom bar (5 of 5), what they do, then Drive AB, Record a curve, Curve along the boundary, Curve round the whole boundary and Draw a straight line on the map On the bar, and AB line on the longest edge, Draw a curve on the map, Tracks and Tram pass here Off](./img/bar-buttons-quick.png)

- Choose from **Drive AB**, **Record a curve**, **Curve along the boundary**,
  **AB line on the longest edge**, **Draw a straight line on the map**, **Draw
  a curve on the map**, **Tracks** and **Tram pass here**, each **On the bar** or
  **Off**. At most five: a sixth is refused. None at first.
- **Curve round the whole boundary** makes that line at once, with no point to tap.
- They stand on the bottom bar after the AB line button, past a thin divider.
  A tap starts what the button of the same name in Quick AB starts, with the
  first pass on the right. **Tracks** opens the Tracks manager, and **Tram pass
  here** makes the pass you are on a
  [highlighted tram pass](/field/tram-passes/#from-the-map-in-one-tap).
- Not while a line is being made: finish or cancel it first. Only the screen in
  control can use them.
- **No A+** among them: a line made in one press takes the heading of that
  moment, and it made crooked lines. The straight one is **Drive AB**, where
  you press A and then B.
- Kept on this computer, for every screen. With the Fork Extra below off they
  are hidden too.
- **Curve along the boundary**, **AB line on the longest edge** and **Draw a
  straight line on the map** have pictures of their own, here and in Quick AB.
- An installer's idea.

![The bottom bar: its usual buttons, a thin divider after the AB line button, then the five quick buttons: Drive AB, Record a curve, Curve along the boundary, Curve round the whole boundary and Draw a straight line on the map](./img/quick-buttons-bar.png)

Fork Extras: **Buttons hidden on the Bar Buttons page**.

## Buttons locked while moving

A bump throws a hand onto the screen, and the wrong button opens another field or takes a
line away. So the buttons that must not be pressed by accident are locked while the tractor
works. A locked button is grey, and a press on it only says why.

![The map with the tractor on a pass at 9 km/h and AutoSteer on. Vehicle & Tool and Field Operations are grey on the left bar, the contour button on the right bar, and the headland buttons and the quick buttons for new lines on the bottom bar. AutoSteer, U-turn, the section buttons, the nudges and the flag keep their colours. The message says Stop, and take AutoSteer off, to use this](./img/buttons-locked.jpg)

_In the simulator, after a press on Field Operations._

| Locked                                 | What                                                                                                                                                                                                                     |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Above 2 km/h, or with AutoSteer on** | Field Operations, Vehicle & Tool, the Steer Wizard, Free Drive, the Field Builder, changes to a boundary, deleting or renaming a line, painting by hand, Tank Full, the settings in Network IO and the settings in File. |
| **Only with AutoSteer on**             | Contour, the next line and Auto Track, choosing a line in Tracks, Quick AB and the quick buttons, making a line longer or shorter, the headland buttons, and the tap on the tractor that turns its direction round.      |

- **These always answer**: AutoSteer, the sections, the U-turn button and its arrows, the
  skip, the nudges, the flag, the camera, the AutoSteer gains, the bug report, and
  everything that closes or cancels. Free Drive can always be switched off.
- You can still make a line while you drive by hand, with the sections on.
- **A map tool left open** waits too: **+ Circles**, **Move**, **+ Polygon**, a boundary, an
  obstacle or a headland line being drawn, or a line being edited on the map. While the
  tractor drives or AutoSteer is on, a touch of the map and **Finish** do nothing but say why.
  **Cancel** and **Undo** always answer. Up to the beta of 30 December 2026 each touch still
  added an obstacle or a point: close the tool before you drive off.
- The hotkeys follow the same rules.
- It is on at first. To switch it off on this computer: **Screen & Alerts › Lock Buttons
  While Moving**, with the tractor stopped.
- It is against a touch by mistake on this screen, nothing more. A question already open
  when the tractor moves off can still be answered.
- The official app locks no button on the screen, only the hotkeys that open a page.
- **Not tried on a tractor yet.**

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
  - It no longer jumps with every bump: Rate is the ground those sections worked
    over the last 30 s of work. Stops and turns are left out of it. After 5 s
    with nothing worked it reads 0, and it is right again at once on the next
    pass. A real change, such as another gear, takes 30 s to show whole. In a
    job's first 2 minutes, Time left uses the speed of the last 30 s too.
- **Ground left and time left**: Remaining is the ground inside the field still
  to paint, and Time left is that ground at the job's own pace, shown in a Pace
  row. The official Remaining is the boundary less the area worked, and its
  time left is at the speed times the whole implement.
- **Work time and Sections on**, under Pace: Work time is the job's time
  moving on or near the field, and Sections on its time with at least one
  section on, in hours and minutes.
  - Work time counts the U-turns, not the stops (a refill, a word with
    someone) or a trip off the field. It is the time the Pace is worked out
    from.
  - Sections on counts wherever the tractor is, moving or not: a section on is
    product going out.
  - Both are kept with the job, so a job opened again goes on from them. Both
    start again when the job's applied area is deleted.
- **Session**, the first row of the trip rows, before Trip area: the ground painted and the work time
  since AgOpenWeb was opened, over every field and job, as "0.32 ha in 0:01".
  For one job worked since AgOpenWeb opened, it is that job's Actual and Work
  time. Closing a field, opening another job or deleting a job's applied area
  takes nothing from it. It starts at 0 each time AgOpenWeb opens and is kept
  nowhere. It goes with **Ground left, time left and work time** off.
- An hour is written **h**: Rate and Pace read ha/h (ac/h in imperial), and
  so does the rate on the status bar's Stats page, where the official app
  writes ha/hr.

### See-through and compact

**Screen & Alerts › Field Card Background** (100 %, 75 %, 50 %, 25 %) sets
how solid the card's background is, so the map shows through it:

![The field data card at 50 %: the map shows through its background, and its words, with a light halo, still read. The card is only as wide as its rows: Total, Worked, Remaining in whole per cent, Time left, Pace in ha/h, Work time, Sections on, Overlap, Actual, Rate, Session (0.27 ha in 0:03), Trip area and Trip distance, then Reset trip and Unpainted in an area side by side](./img/field-card-see-through.png)

- Its words keep an outline and a halo in the card's own colour, so they
  still read over the map. Its buttons stay solid.
- Its rows are closer together, and **Reset trip** and **Unpainted in an
  area** sit side by side, so the card is shorter and narrower at UI size
  115 % and 150 %.
- The card is only as wide as its rows:
  about 204 px at UI size 100 % and 305 px at 150 % on a 1368 × 840 screen
  (it was 252 and 377). When the field's name and the job's do not fit on one
  line, the job's name goes on a line of its own under it. Remaining is in
  whole per cent, with one decimal under 10 %.
- Where it still covers the roll gauge, the zoom buttons or the clock (150 % on
  a short screen), those are hidden while it is open, as a solid card hid
  them.
- The area panel of **Unpainted in an area**, in the card's place, looks the
  same.
- 100 % is the card as it was.

Fork Extras: **Field card beside the buttons**, **Field card see-through and
compact**, **Rate counts the sections on**, **Ground left, time left and work
time**.

## Line nudges told

Every nudge of the line, and its reset, is told on the screen with the pass
after it, for example "Line nudged 20 cm right: now 120 cm>", and written to
the log. A line chosen that opens already nudged is told too, so a line that
runs beside its passes all day is seen at once.

Notes at the same moment are all shown, joined, and a nudge reads as the pass
label shows it: the side as the driver sees it, in inches with imperial units.

A line saved before the app kept the width of its passes, opened with an
implement whose passes it does not fit, shows what is left over as a nudge
nobody made. The app now asks, once the field is open and no other dialog is
showing: **Remove the nudge**, or **Keep it** if the line was nudged on
purpose. It never asks while AutoSteer is on, so the line never moves under
the tractor. Kept, the line is saved with this implement's width and not asked
about again.

A line left for another one keeps the pass and the nudge it was driven on.
Before, a nudge made after the last save was lost when another line was chosen.

## Resume Job shows the work type

Each job in **Resume Job** shows its work type (spraying, seeding…) under its
status, as picked or typed at **New Job**. A job started without one says _No
work type_.

A job started without a work type, or with the wrong one, can get one later: in **Fields and Jobs**, pick the job in
the list, type or pick its work type in the **Work Type** box (called _New
Job — Work Type_ before) and press **Set on Job** beside it. The button stays
greyed until a job of the field is picked and a type is in the box. The job
open in the app can be changed too. The screen then says, for example,
_2026-12-16: work type Seeding_, and the jobs list and **Resume Job** show the
new type. A save that fails says _The work type of … could not be changed_ and
why. The same box still gives a new job its work type at **Start New Job**.

Two more buttons there open what was done in the job picked: the
[job report and the treatment record](/screen/job-records/).

![Fields and Jobs on the Demo field: the job 2026-12-16, started without a work type, is picked in the Jobs list, Seeding is typed in the Work Type box, and the Set on Job button beside the box can be pressed](./img/fields-jobs-set-on-job.png)

## Vehicle & Tool starts on the profiles in use

The lists of **Vehicle & Tool** start on the vehicle and tool profiles in use
each time it opens, and follow them when another screen, a hand test or **New**
loads another. Before, a list could stay on a profile picked on an earlier
visit, and **Configure Tool…** loaded that one instead of the one in use.

## A screen reloads after an update

A screen left open while the app is updated (the tablet's browser, a second
screen) loads the new page by itself, so it never reads the new app's data
with the old page. A restart of the same version changes nothing. Screens
opened before this update still need one reload by hand.

## Speeds in km/h

Speeds, and the messages that mention one, read **km/h** as they did before
the official app changed them to "kph". Their translations still apply.

Fork Extras: **Speeds in km/h**.

## XTE display filter

The light bar's distance from the line wanders a centimetre or two either side
of 0, even when the tractor steers well. With this extra on, a distance under
**Minimum deviation** shows as 0 until it has stayed on one side of the line
for **Deviation duration**. A larger one shows at once, and once shown the
number is the real distance until the line is crossed. It holds a small
distance back for a moment; it does not average.

- **Off at first.** Switch it on in **File / Application Menu › Fork Extras ›
  Map and screen**.
- With it on, **tap the light bar's number** to set it, or go to **Screen &
  Alerts › Guidance Bar › XTE Display Filter…**.
- **Minimum deviation**: 0 to 5 cm, 1.5 cm at first. **Deviation duration**:
  0 to 5 s, 2 s at first. 0 in either one: no filtering.
- Each is a slider with **−** and **+**, like AutoSteer's Steer Response, so
  no keyboard comes up on a tablet. The value box beside it can still be
  tapped to type a value.
- The line at the bottom shows the real distance and the one shown, as you
  drive.
- It starts again on another line and on each new pass, after a U-turn too: a
  small distance there shows as 0 at first.
- Kept with the vehicle, with its AutoSteer settings, and saved at once.
- The light bar's number, arrow and lights follow the number shown. The
  steering, the logs, the XTE chart and a bug report keep the real distance.
- The idea is from **DaneR**, who makes an AgOpenWeb variant too, with its two settings
  ([credits](/about/credits/#ideas)). It was written here from the description.

![The XTE Display Filter panel: what it does, Minimum deviation 1.5 cm and Deviation duration 2.0 s, each a value box, − and + buttons and a slider, 0 on either one: no filtering, and the live line Real 0.8 cm L · shown 0.0 cm](./img/xte-display-filter.png)

_In the simulator, just after the line was moved 1 cm: the tractor is 0.8 cm
left of it, and the light bar still shows 0._

Fork Extras: **XTE display filter**.

## The diagnostics line

A line under the status bar: this screen's frame rate (**FPS**), the time to
the host and back (**LINK**), and the time from a GPS fix to the steering
command sent (**CTRL**). Off at first, as in the official app, where it shows
only with a `.show_dev_overlay` file in the AgOpenWeb folder (that still
works).

Fork Extras: **Diagnostics line (FPS, LINK, CTRL)**.

## Distance to the RTK base

The app says how far away the RTK base is, in two places:

- **Tap the fix** on the status bar: the **Base** line of the GPS card.
- **Network IO**, the arrow on the GPS line: **RTK base** in **System Data**,
  by the correction age.

| The GPS card, corrections by NTRIP                                                                            | System Data, corrections by radio                                                                       |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| ![The lower part of the GPS card: Fix RTK Fixed, Age 0.0, and the line Base 13.1 km](./img/gps-card-base.png) | ![The Quality part of System Data, with RTK base 1.2 km (radio) under HDOP](./img/system-data-base.png) |

_In the simulator, with pretend bases._

- There is nothing to set: the base sends its own position in its corrections
  (RTCM message 1005 or 1006).
- **(virtual)** after the distance: the network works out a station near the
  tractor, so the distance says little.
- **(radio)** after the distance: the corrections come from a base of your own
  by radio, on the steer module. The module shares them on the tractor's
  network, and the app reads the base's position there. It needs this fork's
  firmware of 12 December 2026 or newer on the steer module.
- While NTRIP delivers, the distance is to NTRIP's base.
- A dash (—): no corrections are heard, or the base does not send its position.
  With a radio also when the firmware is older or the board is of another make,
  and 15 seconds after the radio goes silent.
- Not tried with a real base yet.
- The idea is from Derek, an installer ([credits](/about/credits/#ideas)). This has no
  switch.

## The battery on the status bar

The far right of the status bar shows the tablet's battery, and whether the
charger is there. If the plug shakes loose in the cab, you see it before the
tablet goes off.

![The status bar twice: on the charger, a battery with a green fill, a bolt and 65 % under it; with no charger, the whole sign in red, no bolt, 41 %](./img/battery-sign.png)

_In the simulator, with a pretend battery._

- **Green with a bolt**: the charger is there. It stays green with the battery
  full, or when the tablet stops charging at 80 or 85 % to spare it.
- **All red, no bolt**: it runs on the battery.
- It is the battery of the device AgOpenWeb runs on. A second screen shows that
  same battery, not its own.
- A computer with no battery shows no sign.
- An installer's idea. This has no switch.

## Screen brightness

A screen bright enough for the sun is too bright in the cab at night. **Screen &
Alerts › Screen Brightness** has three ways:

- **System**, as it comes: AgOpenWeb leaves the screen alone, as the official app
  does.
- **Fixed**: one level, 40, 60, 80 or 100 %.
- **Follows Light**: brighter in daylight and dimmer at night, by the tablet's own
  light sensor. Choose the level **In the Dark** and the one **In Daylight**.

![The Screen Brightness part of Screen & Alerts with Follows Light chosen: In the Dark 20 %, In Daylight 100 %, and under them Light 500 lux, Screen 73 %](./img/screen-brightness.png)

_The light and the level in this picture were put in by hand. **Not tried on a tablet
yet.**_

With the levels it starts with:

| Light                                         | Screen |
| --------------------------------------------- | ------ |
| 5 lux or less, the cab at night               | 20 %   |
| 50 lux                                        | 47 %   |
| 500 lux                                       | 73 %   |
| 5,000 lux or more, daylight through the glass | 100 %  |

- Out of a shed it brightens in about 2 s. It dims over about 15 s, so the shadow of a
  tree does not darken the screen.
- With **System** again, or when AgOpenWeb closes, the brightness from before comes back.
- It shows only where it works: in the **Windows** app, on the screen of the computer
  AgOpenWeb runs on, when that screen's brightness can be set (a tablet or a laptop).
  **Follows Light** shows only with a light sensor. A phone or a second screen does not
  have it.
- Windows can change the brightness by itself too. When that is on, a line under the
  buttons asks you to switch it off in Windows (**Settings › System › Display**).
- This has no switch.

## View All Settings

**File / Application Menu › View All Settings** shows every setting in use on one page.
Nothing is changed there.

![The View All Settings page: a search box, the buttons Copy Image, Save Image and Save Values, a button for each group (Vehicle, GPS, Roll, Tool, U-Turn, Tram, Machine, Display, AutoSteer), a green box that says Saved as … in AgOpenWeb's AllSettings folder with the Download button beside it, and the settings in four columns, such as Drawbar pin 1.1 m and Look ahead on 1 s](./img/view-all-settings.png)

- Each setting has the name its own page gives it, with its unit. The official page
  has the names from the code (`threePointHitchLength`), with no units.
- The columns only scroll down. On a phone there is one column.
- **Search settings** leaves only the ones with that text in the name or the value.
  The buttons under it go straight to a group.
- **Copy Image** copies the whole list as a picture, to paste in a message. A screen
  that can't copy pictures says so: use Save Image there.
- **Save Image** (a picture) and **Save Values** (text) save the list in the
  `AllSettings` folder of the data folder, with the profiles' names and the time in
  the file's name. **Download** then brings that file to the device in your hand.
- A box above the list says how it went: **green** with a tick when the file is saved
  or the picture copied, **red** with a cross and the reason when it is not.
- Only the screen in control can save.
- This has no switch.

## Web cards

The official app has the web cards built in but switched off. This fork runs
them: the modules' own web pages (sprayer, seed drill, steer module) open in
cards beside the map.

- **⚙ › Search the network** finds the modules' pages: first the ones that
  announce themselves (mDNS), then by asking each address on the local
  network. A module found is asked for its own name, so it is listed by name.
- Each card has a zoom button, and its header buttons are big enough to hit in
  a moving cab.
- Dragged up, a card stops under the status bar. Up to the beta of 30 December 2026 it goes
  under the bar, and can then be neither moved nor closed. The same for the charts and the
  VT cards.
- A search that can't finish shows what it found so far and says _The search
  did not finish_.

Fork Extras: **Web cards**.

## Long curves on an older PC

With a boundary curve and its extra guidelines, the map was drawn at 7 Hz
on an older PC, and the screen froze. Long lines are now drawn with only the
points that show, and a guideline that doesn't enter the field is not drawn.
One that crosses only a narrow strip of the field is drawn.
This has no switch.
