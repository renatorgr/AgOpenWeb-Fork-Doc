---
title: Guided hand tests
description: Load a list of tests to do by hand, and the app shows each step, records how it went, and can set up the field, the profiles and the simulator for you.
sidebar:
  order: 6
---

Some changes can only be checked by hand: on the tractor, on the bench, in the
simulator. This fork can **guide you through those tests**: load the list as a
pack file, pick a test, and a window over the map shows each step. You say how
each step went, and the result is kept.

**You drive.** The guide never turns on AutoSteer, the sections or Bench, never
switches the simulator, and never changes a steering setting.

## Doing a test

![The Hand Tests window over the map, showing step 1 of 3 of an example test: what to do, what should happen, what the app saw so far (AutoSteer on), and the As Expected, Not as Expected, Back, Note and Stop Test buttons](./img/hand-tests-screen.jpg)

1. **File / Application Menu › Simulator › Hand Tests** opens the window, at the
   top right of the map.
2. **Load Tests…** picks a pack file (`.json`, 512 kB at most). It is kept and
   read again at the next start.
3. The list groups the tests by machine or place, with the minutes each takes
   and the last result (✅ passed, ❌ failed, ⏹ stopped). Tap a group's
   header to fold its tests (▾ / ▸).
4. Tap a test to start it. The window shows **Do** and **Should** for each
   step, and the buttons **As Expected**, **Not as Expected** (opens a note),
   **◀ Back**, **Note…** and **Stop Test**.
5. At the end it asks **Passed** or **Failed**.

| The list                                                                                                                                                                                                                                                                               | A step                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| ![The Hand Tests window with an example pack: the Simulator group open with two tests, each with its minutes and steps, the Tractor group folded, Done today, Copy and Load Tests, and the Shared folder block with Sync Now, Find Drive Folder and Folder](./img/hand-tests-list.png) | ![A test's step: Do, Should, and the buttons to answer it](./img/hand-tests-step.png) |

_An example pack, made for these pages._

- **Failed** offers a bug report with the title and description already
  written: the test, the step it failed at, your note, and each step with what
  you said of it.
- **Bug Report** opened from the menu while a test is being done is filled
  with that test, at the step it is on. Words you typed there are kept.
- **Done today** is one line to copy into a chat, such as
  `Hand tests 30 Nov: 73 ✅, 60 ❌`.
- While a test runs, what the app tells you (messages, alarms, AutoSteer on
  and off) is noted with it and shown under **Seen by the app**, so a result
  says what the app did as well as what you saw.

## See the map through the window

**◐** on the window's top line makes it see-through: its ground and buttons
at 25 %, the words outlined, in the list and during a test. Tap it again for a
solid window. This choice and the groups folded are kept by that screen's
browser.

![The Hand Tests window see-through over the map: the tractor and its seed drill show through the window's ground, the tests and buttons still readable](./img/hand-tests-see-through.png)

## A shared folder

The tests and the results can go through a folder of a cloud drive on the
computer (Google Drive for desktop, for example), so a new list reaches the
tablet and the results come back without copying files by hand. Under the
list, **Shared folder**:

- **Find Drive Folder** looks for the folder in the computer's cloud drives;
  **Folder…** takes a path typed in.
- **Sync Now** looks at once. The window also looks when the list opens with
  no test being done.
- A look loads the folder's newest `.json` file with `hand-tests` in its
  name, when it is not the pack in use (during a test it waits for the end),
  and copies your results there as `hand-test-results-<computer>.jsonl`.
- The folder chosen is kept for that computer. With none, the tests come from
  **Load Tests…** and the results stay on the computer.

## Tests the app sets up

A test can ask the app to prepare it first. **Prepare** then, in order:

- checks what the test needs (the simulator on, the real receiver, RTK fixed):
  you switch these, the app only says what is missing;
- loads the vehicle and tool profiles, and puts yours back when the test ends;
- makes a **copy** of a field with the test's obstacles and lines drawn in it,
  and opens it, with a new job if the test needs nothing painted;
- sets the U-turn skip, chooses the line, and puts the simulator at the
  test's start.

**Nothing is ever drawn in your real fields**: only in a copy marked as made
for the tests. Nothing is changed while AutoSteer is on or the real tractor
moves. **I'll Set It Up** skips this, and you set it up yourself.

## A pass the app follows

A test that measures something on a pass is spoilt by small things: an option
left as it was, the implement lowered too soon, the U-turn to the wrong side.
When the test's step names the pass and the settings it needs, a coloured box at
the top of the window says what to do next, also with the window folded:

- **Before the pass:** a setting to put right, and how far away the pass is and
  on which side.
- **On the pass:** AutoSteer off or no RTK, when to lower the implement (not while
  it is still turned more than 15° to the tractor), where to lift it, and a U-turn
  planned to the wrong side.
- **At its end:** whether the pass is good, or does not count and why.

What to do now also comes once as a message with a sound.

The metres still to go are counted down in large figures, with a bar that
empties over the last 30 m. **Metres always mean wait.** At the place itself they
give way to **NOW** in a filled yellow box: do it at once.

![Four of the boxes. Keep the implement UP until NOW shows, lower in 24 m. LOWER the implement at once, with LOWER NOW in a yellow box. The implement is down, get ready, but keep it DOWN until NOW shows, lift in 12 m. In green: Pass 2L is good, LIFT the implement at once, with LIFT NOW in a yellow box](./img/hand-test-countdown.png)

:::note[Next beta]
<!-- next-beta #785 -->

Not in the beta of 26 December 2026: it comes with the next one. There, the
box has no NOW. It counts the metres to the last place where it may still be done
(**LOWER WITHIN**, **LIFT WITHIN**), so do not wait for its zero.
:::

**A pass counts** when its whole measured part was driven within 1 m of it, with
AutoSteer on, RTK fixed, the settings as asked, and the implement lowered in its
place and kept down. The app then marks the step by itself and shows the next one,
so your hands stay on the wheel. At the end it says which passes are still to be
driven.

The app **only looks**. It lowers and lifts nothing, steers nothing and changes no
setting. It knows that the implement is in work from the work switch, or from the
sections when there is none. The implement counts as up only after the switch has
said so for 3 seconds, so a sensor that drops out for a moment does not spoil a
pass.

## Results and the pack format

Results are kept in `HandTests/results.jsonl` in the data folder, one line per
test, never rewritten. The pack's format is described in the fork's
[HAND_TESTS.md](https://github.com/renatorgr/AgOpenWeb/blob/implements-extras/Docs/HAND_TESTS.md).

This is not on the Fork Extras page: it does nothing until a pack is loaded.
