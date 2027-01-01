---
title: Credits and licences
description: Whose work the fork, its modules and this site are built on, with the links and the licences. Who gave the ideas.
sidebar:
  order: 8
---

This fork is under the
[Apache License 2.0](https://github.com/renatorgr/AgOpenWeb/blob/implements-extras/LICENSE.md),
as the official app. It is built on the work of others. Thank you to all of them.

## In the app

| Project                                                                                              | Who made it                         | What it does here                                                                                 | Licence    |
| ---------------------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------------------------------------------------------------------------------- | ---------- |
| [AgOpenWeb](https://github.com/AgOpenGPS-Official/AgOpenWeb)                                         | chriskinal and contributors         | The official app this fork is made from                                                           | Apache 2.0 |
| [AgOpenGPS](https://github.com/AgOpenGPS-Official/AgOpenGPS)                                         | Brian Tischler and contributors     | The program that AgOpenWeb is a new version of: much of the guidance code, most icons, all sounds | Apache 2.0 |
| [SharpIsoTerm](https://github.com/chriskinal/SharpIsoTerm)                                           | chriskinal and contributors         | The ISOBUS implements' screens (VT card)                                                          | MIT        |
| [AgIsoStack++](https://github.com/Open-Agriculture/AgIsoStack-plus-plus)                             | Open-Agriculture                    | The ISOBUS inside SharpIsoTerm                                                                    | MIT        |
| [CanvasKit and Skia](https://github.com/google/skia), [SkiaSharp](https://github.com/mono/SkiaSharp) | Google; Microsoft, Xamarin          | Draw the map and the pictures                                                                     | BSD, MIT   |
| [Fields2Cover](https://github.com/Fields2Cover/Fields2Cover)                                         | Gonzalo Mier, Wageningen University | The order of the passes (snake, spiral)                                                           | BSD        |
| [Self-driving-vehicle](https://github.com/Habrador/Self-driving-vehicle)                             | Erik Nordeus                        | The curve of a manual U-turn (Dubins)                                                             | MIT        |
| [Dubins-Curves](https://github.com/AndrewWalker/Dubins-Curves)                                       | Andrew Walker                       | The formulas behind the way through the headland at a dead end                                    | MIT        |
| [Clipper2](https://github.com/AngusJohnson/Clipper2)                                                 | Angus Johnson                       | Cuts and grows boundaries and headlands                                                           | Boost      |
| [ISOXML.net](https://github.com/dev4Agriculture/isoxml-dotnet)                                       | dev4Agriculture                     | Reads and writes ISOXML tasks                                                                     | Apache 2.0 |
| [Photino](https://github.com/tryphotino/photino.NET)                                                 | TryPhotino                          | The program's window                                                                              | Apache 2.0 |
| [.NET](https://github.com/dotnet/runtime)                                                            | Microsoft and the .NET Foundation   | What the program runs on                                                                          | MIT        |
| [Translations](https://hosted.weblate.org/projects/agopengps/agopenweb/)                             | The volunteers on Weblate           | The app's words in other languages                                                                | Apache 2.0 |

Every library, with who made it and the text of its licence, is in
[THIRD-PARTY-NOTICES.txt](https://github.com/renatorgr/AgOpenWeb/blob/implements-extras/THIRD-PARTY-NOTICES.txt).

**In the app itself**, the list is in **File / Application Menu › About › Credits and Licences**,
with a button for the text of each licence. It shows with no internet too, and the file goes
with every download. (_Next beta._)<!-- next-beta #903 -->

![Credits and Licences in the app: the list begins with AgOpenWeb (the official app), AgOpenGPS, Fields2Cover, Self-driving-vehicle and Dubins-Curves, each with its link, who made it, the licence and what it does. Under it the buttons All the notices, AgOpenWeb's licence, .NET, .NET for Android, Skia, Photino and .NET Community Toolkit](./img/credits-in-app.png)

## Programs it works with

They are not in the app: each is installed on its own.

| Project                                                                        | Who made it                                     | How it works with this fork                                                                                                                |
| ------------------------------------------------------------------------------ | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| [can-tcp-hub](https://github.com/gunicsba/can-tcp-hub)                         | Balázs Gunics (gunicsba)                        | Shares one CAN adapter between several programs. The VT card's "CANlink on the network" was made to work with it and tried with it.        |
| [AOG-TaskController](https://github.com/AgOpenGPS-Official/AOG-TaskController) | Balázs Gunics, Sujan Dumaru, GwnDaan and others | Switches an ISOBUS implement's sections                                                                                                    |
| [Boards](https://github.com/AgOpenGPS-Official/Boards)                         | AgOpenGPS and contributors                      | The steering, section and GPS boards and their programs. [This fork's boards](https://github.com/renatorgr/Boards) have their own credits. |

## Ideas

No code was taken for these.

- **DaneR**, who makes an AgOpenWeb variant too: the [XTE display filter](/screen/screen-extras/#xte-display-filter) (Fork Extras), with its two settings. It was written here from the description.
- **Derek**, who installs these systems: [highlighted tram passes](/field/tram-passes/), [the installer lock](/about/installer-lock/), [forwards or reverse known at the start](/steering/start-direction/), [the distance to the RTK base](/screen/screen-extras/#distance-to-the-rtk-base) and more, and many tests.
- Many other changes started as an idea or a test of farmers and installers who use the app.

## Methods from published papers

The shortest curves between two places: L. E. Dubins (1957), A. M. Shkel and V. Lumelsky (2001). The search for a way round (Hybrid A*): D. Dolgov, S. Thrun, M. Montemerlo and J. Diebel (2008). The distance to the nearest edge: P. Felzenszwalb and D. Huttenlocher (2012). The smoothing of the way round an obstacle: J.-M. Lasry and P.-L. Lions (1986).

## Tools and pictures

The icons of the map's bars were enlarged with [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) by Xintao Wang and others. The satellite pictures come from Bing Maps, by Microsoft.

## The modules' programs and boards

The list, with the licences, is in the
[Boards repository](https://github.com/renatorgr/Boards#credits-and-licence), and in the README of
each program and board there. Their programs are under the GNU General Public License v3 or later.

## This site

| Project                                                                                                                                                               | Who made it                                         | What it does here                                                                  | Licence    |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------- |
| [AgOpenWeb-Doc](https://github.com/AgOpenGPS-Official/AgOpenWeb-Doc) and the [AgOpenGPS documentation](https://github.com/AgOpenGPS-Official/AgOpenGPS-Documentation) | The AgOpenGPS community                             | The official docs sites: this one's tooling and design started as a copy of theirs | MIT        |
| [AgOpenWeb](https://github.com/AgOpenGPS-Official/AgOpenWeb)                                                                                                          | chriskinal and contributors                         | The tractor in the logo is made from the app's own picture, in another colour      | Apache 2.0 |
| [Astro](https://github.com/withastro/astro) (`astro`, `@astrojs/markdown-satteri`)                                                                                    | The Astro contributors                              | Builds the pages                                                                   | MIT        |
| [Starlight](https://github.com/withastro/starlight) (`@astrojs/starlight`)                                                                                            | The Astro contributors                              | The layout, the menu and the icons                                                 | MIT        |
| [Pagefind](https://github.com/Pagefind/pagefind)                                                                                                                      | The Pagefind contributors                           | The search box                                                                     | MIT        |
| [starlight-image-zoom](https://github.com/HiDeoo/starlight-image-zoom) (`starlight-image-zoom`)                                                                       | HiDeoo                                              | Opens a picture larger                                                             | MIT        |
| [Source Sans 3](https://github.com/adobe-fonts/source-sans) (`@fontsource-variable/source-sans-3`)                                                                    | Adobe                                               | The font of the text                                                               | OFL 1.1    |
| [Barlow](https://github.com/jpt/barlow) (`@fontsource/barlow-semi-condensed`)                                                                                         | The Barlow Project Authors                          | The font of the titles                                                             | OFL 1.1    |
| [sharp](https://github.com/lovell/sharp) (`sharp`)                                                                                                                    | Lovell Fuller and contributors                      | Makes the pictures smaller as the site is built                                    | Apache 2.0 |
| [Prettier](https://github.com/prettier/prettier) (`prettier`) and its [Astro plugin](https://github.com/withastro/prettier-plugin-astro) (`prettier-plugin-astro`)    | James Long and contributors; the Astro contributors | Keep the files tidy                                                                | MIT        |

The [text of each licence](/third-party-notices.txt) is in one file.

## Is something of yours here?

If it is here without your name, or not as you want it, please
[open an issue](https://github.com/renatorgr/AgOpenWeb/issues).
