---
title: This fork
description: What renatorgr/AgOpenWeb is, how it follows the official AgOpenWeb, and where to read about the rest of the app.
sidebar:
  order: 1
childList: true
---

**renatorgr/AgOpenWeb** is a **fork** of the official
[AgOpenWeb](https://github.com/AgOpenGPS-Official/AgOpenWeb). It is used every
day on one farm with a sprayer, a no-till seed drill and three tractors, and
the changes come from that work.

## The official app, plus extras

- **Everything the official app does, this fork does too.** Each day the
  newest official `develop` is merged in, after the tests pass.
- **On top of that come the extras:** implement pictures and an implement GPS,
  obstacles you can go round, more U-turn choices, steering tests, its own bug
  report route, and more. The sections on the left list them.
- **Most extras are offered to the official project too.** When the official
  app takes one, it comes off these pages.

So for installing, connecting the modules, NTRIP, setting up the vehicle and
the tool, fields, guidance lines and section control, read the
[official docs](https://docs.agopenweb.org). Those pages are right for this
version too. These pages only say what is added or done differently.

## How to tell it from the official app

- **File / Application Menu › About** says **Fork: renatorgr/AgOpenWeb
  (implements-extras)**, a link to this fork's branch on GitHub, and under it
  **With changes not in the official version**.
- The app is called **AgOpenWeb (fork)**: in the browser tab, the desktop
  window, the page a desktop shows when it only serves other screens, the
  Android app under its icon and in its notification, the iPad app (built
  yourself: the beta has none), and a page installed from the browser.
- On Android it is an app of its own, installed beside the official app, with
  its own folder: see [On Android](/about/download/#on-android). It can open
  [by itself when the tablet is switched on](/about/download/#opening-by-itself-when-the-tablet-is-switched-on).
- On Windows, closing its window can also
  [switch the computer off](/about/download/#closing-it-and-switching-the-computer-off-windows)
  (_Next beta._)<!-- next-beta #757 -->.
- Its icon is the AgOpenWeb logo with its pin in red, so it stands apart from
  the official app's beside it, on every system.
- While it starts, the desktop window, the Android app and the iPad app show
  the whole red pin above **Starting AgOpenWeb (fork)…**, where the official
  app shows only a line of text (version 26.8.1) or its own logo (the version
  after it).

![The fork's app icon: the AgOpenWeb logo, a round picture of green fields and a sun, inside a red map pin](./img/fork-app-icon.png)

![The top of About: AgOpenWeb, Version 26.8.1 and the commit, then Fork: renatorgr/AgOpenWeb (implements-extras) as a blue link, and With changes not in the official version](./img/about-fork.png)

## Each extra can be switched off

The [Fork Extras page](/about/fork-extras/) in the app switches most extras off
on that computer. An extra switched off works the official way at that point,
so you can try without it without installing another build.

The safety stops, the bug fixes and the log lines have no switch: with every
extra off this is still not the official app. For that, install the official
one.

## Tested how

- Changes run through the official app's tests and this fork's own on every
  change, and through whole simulated field jobs on real field shapes every
  night.
- Then they are tried by hand: on the bench, in the simulator, and on the
  tractor. The app can [guide you through those hand tests](/screen/hand-tests/).
- A page says when something has only been tried in the simulator.

### Pages in this section
