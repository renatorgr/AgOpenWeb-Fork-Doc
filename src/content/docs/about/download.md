---
title: Download and install
description: Where the beta build of this fork is, how it is made, and how to install it.
sidebar:
  order: 2
---

## The beta build

Get the [beta build of this fork](https://github.com/renatorgr/AgOpenWeb/releases/tag/beta)
from GitHub.

- It has the official beta's files for Windows, Linux and Android, but no
  macOS `.dmg` (see [Installing](#installing)).
- Its title says when it was built and from which commit.
- It is built by hand, not on a schedule, usually once the changes in it have
  had a clean night of simulated jobs.

## Do these pages match your beta?

These pages follow this fork's code, which is often a few days ahead of the
beta. Under each page's title is the date the page was last changed and the
date of the latest beta. What the latest beta does not have yet is marked
**Next beta**. When a new beta is out, those marks go.

:::caution[Links to the official downloads]
The official docs and the app's own README point to the official releases.
Those give you the official build, without this fork's changes.
:::

## Installing

Install it as the official app: follow
[Install](https://docs.agopenweb.org/software/install/) in the official docs
for your system. The same hardware, settings and fields work.

:::caution[On Android]
The fork's Android app of the beta of 15 December 2026 has the official app's
name inside (`com.agopenweb.android`) but another signing key, so Android will
not install it over the official app. Uninstalling the official app deletes
its folder with your fields and profiles, so copy it off first:

1. Connect the tablet to a computer by USB (**File transfer**) and copy
   `Android/data/com.agopenweb.android/files/AgOpenWeb` to the computer.
2. Uninstall the official app, then install the fork's APK.
3. Start the fork's app once and close it.
4. Copy the `AgOpenWeb` folder back to the same place.
   :::

There is no fork build to download for a Mac: build it yourself (see
[The branches](#the-branches)). A Mac or an iPad can also show the fork's
screen in its browser, from the computer that runs it: see
[Using a second screen](https://docs.agopenweb.org/software/install/second-screen/).

## Keeping it up to date

When a new beta is out, download it and install it the same way. The beta
release on GitHub always holds the newest one.

## The branches

If you build the app yourself:

| Branch                   | What it holds                                                       |
| ------------------------ | ------------------------------------------------------------------- |
| `implements-extras`      | The default branch: the official `develop` plus this fork's changes |
| `develop`                | An exact copy of the official `develop`                             |
| `sync-implements-extras` | The daily update on its way in                                      |

Until 30 November 2026 `implements-extras` was called `pulverizador`. GitHub
sends old links to the new name.

Building it is as for the official app: see the
[README](https://github.com/renatorgr/AgOpenWeb#readme).
