---
title: Download and install
description: Where the beta build of this fork is, how it is made, and how to install it.
sidebar:
  order: 2
---

## The beta build

Get the [beta build of this fork](https://github.com/renatorgr/AgOpenWeb/releases/tag/beta)
from GitHub.

- It has the same files as the official beta.
- Its title says when it was built and from which commit.
- It is built by hand, not on a schedule, once the changes in it have had a
  clean night of simulated jobs.

:::caution[Links to the official downloads]
The official docs and the app's own README point to the official releases.
Those give you the official build, without this fork's changes.
:::

## Installing

Install it as the official app: follow
[Install](https://docs.agopenweb.org/software/install/) in the official docs
for your system. The same hardware, settings and fields work.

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
