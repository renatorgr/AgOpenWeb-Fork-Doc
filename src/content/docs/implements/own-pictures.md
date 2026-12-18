---
title: Your own machine pictures
description: Import a drawing you made of your tractor or implement to show it on the map in place of the app's picture - how to use a pack, the two example packs, and how to make one by hand.
sidebar:
  order: 3
---

:::note[Next beta]
<!-- next-beta #697 -->

Not in the beta of 18 December 2026: this page is for the next beta.
:::

The map draws the tractor and the implement with the app's own pictures. You
can import a picture you drew yourself (a better drawing of your own tractor,
or a machine the app has no picture of) and choose it in the vehicle or tool
profile. The map then draws your picture, at its own scale, in place of the
app's.

:::caution[A drawing only]
Guidance, the sections, the coverage, the U-turns and every check go by the
profile's measures, as before. A picture whose measures differ from the
profile's is still drawn as it was drawn, and the profile screen says so.
:::

It is part of **Map drawings** on the [Fork Extras page](/about/fork-extras/).
With it off, the rows below are hidden and the map draws the official way.

![Close up of the map: the example tractor, teal with a light grey cab roof, pulling the example trailed seed drill, orange with three hoppers and a row of coulters, on its drawbar](./img/own-pictures-map.png)

_In the simulator: the two example packs, a tractor and a 3 m trailed seed
drill, drawn in place of the app's own pictures._

## Using a pack

1. On **Configure Vehicle… › Vehicle** (under the wheels and tyres), or on
   **Configure Tool… › Tool › Type** (under **Picture on the map**):
   **Imported drawing › Import a picture…**, and pick the pack's `.zip`. The
   app opens the zip itself: there is nothing to unpack.
2. A pack made for this vehicle or tool type is chosen at once. Another one is
   kept, and can be chosen where it fits: a tractor picture for a tractor, a
   trailed implement for a trailing or TBT tool, and so on.
3. **Save the pack** downloads it again as a `.zip`, to keep it or to take it
   to another tablet. **Delete** (press it twice) takes it out of the app: the
   profiles that chose it draw the app's own picture until it is imported
   again.

![Vehicle Configuration, Vehicle tab: Imported drawing set to Example tractor, the buttons Import a picture…, Save the pack and Delete, then Example tractor imported, who drew it and its licence, Drawing only, and Its wheelbase is 2.60 m, the profile's 3.80 m: it is drawn at its own scale](./img/own-pictures-vehicle.png)

Under the list are who drew the picture and its licence, and a note when a
measure of the drawing is more than 10 cm and more than a tenth off the
profile's: the wheelbase for a vehicle, the working width and the distance
from the hitch to the working line for an implement. The picture is still
drawn at its own scale: draw it again, or check the profile, until the note
goes.

![Tool Configuration, Type tab: Imported drawing set to Example trailed seed drill 3 m, the same three buttons, and the note Its working width is 3.00 m, the profile's 7.50 m: it is drawn at its own scale](./img/own-pictures-tool.png)

- Only the screen in control imports and deletes. Every screen sees the
  pictures.
- A profile copied from another computer names its picture by an id. Import
  the same `.zip` there and it is found; until then the map shows the app's
  own picture, and the profile says so.

## The two example packs

Two made-up machines, free to use and to change (CC BY 4.0), are in the fork's
[`Docs/machine-pictures`](https://github.com/renatorgr/AgOpenWeb/tree/implements-extras/Docs/machine-pictures)
folder:

| Pack                                                                                                                                | Kind    | Scale    | Measures                                       |
| ----------------------------------------------------------------------------------------------------------------------------------- | ------- | -------- | ---------------------------------------------- |
| [example-tractor.zip](https://github.com/renatorgr/AgOpenWeb/raw/implements-extras/Docs/machine-pictures/example-tractor.zip)       | tractor | 200 px/m | wheelbase 2.6 m, track 1.9 m                   |
| [example-seed-drill.zip](https://github.com/renatorgr/AgOpenWeb/raw/implements-extras/Docs/machine-pictures/example-seed-drill.zip) | trailed | 150 px/m | works 3.0 m wide, 3.3 m behind the drawbar pin |

The folders beside the zips hold the same two files unpacked, to look at.
[`Tools/machine-picture-examples.py`](https://github.com/renatorgr/AgOpenWeb/blob/implements-extras/Tools/machine-picture-examples.py)
(Python with Pillow) draws them: a good start for drawing a machine of your own
in code.

## What a pack is

One `.zip` with two files at its top, nothing else and no folder:

- `picture.png`: the machine seen from straight above, **front up**, the
  machine straight (not turned), on a **transparent** background, in the
  drawing's own colours. At most 2048 pixels each way and 4 MB.
- `machine.json`: what the picture is, and where its axles or its hitch are,
  in the picture's pixels.

![The two example pictures on a 50 pixel grid. The tractor: frontAxle at 270, 250 and rearAxle at 270, 770, 520 pixels apart, which is the 2.6 m wheelbase at 200 pixels a metre. The seed drill: hitch at 310, 22 on the drawbar eye, workLine at 517 across the coulters, and workWidth 3 m = 450 pixels at 150 pixels a metre](./img/own-pictures-points.png)

_Where the example packs' points are. Points are counted in pixels from the
picture's top left corner._

### machine.json for a vehicle

```json
{
  "format": "agopenweb-machine-picture",
  "version": 1,
  "name": "Example tractor",
  "author": "your-github-login",
  "licence": "CC BY 4.0",
  "kind": "tractor",
  "pixelsPerMetre": 200,
  "rearAxle": [270, 770],
  "frontAxle": [270, 250]
}
```

### machine.json for an implement

```json
{
  "format": "agopenweb-machine-picture",
  "version": 1,
  "name": "Example trailed seed drill 3 m",
  "author": "your-github-login",
  "licence": "CC BY 4.0",
  "kind": "trailed",
  "pixelsPerMetre": 150,
  "hitch": [310, 22],
  "workLine": 517,
  "workWidth": 3
}
```

### The fields

Points are `[x, y]` in the picture's pixels from its **top left corner**, x to
the right, y down. Numbers may have decimals. Every field below is needed, and
no other field is taken: a field the app does not know refuses the pack, so a
typing mistake is never passed over without a word.

| Field                   | What it is                                                                                                                                                             |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `format`                | Always `"agopenweb-machine-picture"`.                                                                                                                                  |
| `version`               | Always `1`. A pack made for a newer version is refused by an older app, with a message.                                                                                |
| `name`                  | The name shown in the list, up to 60 characters.                                                                                                                       |
| `author`                | Who drew it, up to 60 characters: a GitHub login is good.                                                                                                              |
| `licence`               | What others may do with it, up to 40 characters. `CC BY 4.0` is suggested: anyone may use and change it, naming the author.                                            |
| `kind`                  | `tractor`, `combine` or `articulated` for a vehicle; `front`, `rear` or `trailed` for an implement.                                                                    |
| `pixelsPerMetre`        | The picture's scale: how many pixels one metre on the ground is, 5 to 1000.                                                                                            |
| `rearAxle`, `frontAxle` | A vehicle: the middle of each axle. The front axle straight above the rear one (within 0.2 m), 0.5 to 20 m apart.                                                      |
| `hitch`                 | An implement: where it hangs on the tractor. A front or rear implement: the middle of its 3-point hitch pins. A trailed one: its drawbar pin (the eye's centre).       |
| `workLine`              | An implement: the y (pixels from the top) of the line where it works: the coulters, the discs, the boom's nozzles. Below the hitch, or above it for a front implement. |
| `workWidth`             | An implement: its working width in metres, 0.1 to 60.                                                                                                                  |

The texts are plain text, with no line breaks. The app shows them as text,
never as part of the page.

### Where the map puts it

- A **tractor** is placed by its rear axle, a **combine** by its front (drive)
  axle, an **articulated** tractor by the middle between its two axles, as the
  app's own pictures are.
- A **front** or **rear** implement is placed with its `hitch` on the
  vehicle's front or rear 3-point hitch (**Vehicle › Hitch**), a **trailed**
  one with its `hitch` on the drawbar pin, turning with the implement.
- The GPS antennas are drawn over a vehicle picture as over the app's own, and
  the sections' thin strip over an implement picture.
- For now the whole picture is drawn still: no front wheels turning, no tyres
  rolling, no lights, no plough changing side.

## Make one by hand

There is no pack maker in the app yet. Any drawing program that saves a PNG
with transparency will do (GIMP, Inkscape, Krita, Photopea in a browser...).

1. **Draw the machine from above, front up, straight**, on a transparent
   background. A photo taken from above works too, cut out of its background.
   Leave out makers' logos and names: the pack is yours to share.
2. **Choose a scale.** Measure one thing on the real machine (the wheelbase,
   the working width) and the same thing on the picture in pixels:
   `pixelsPerMetre` = pixels ÷ metres. 100 to 200 is plenty for a map.
3. **Find the points.** Most programs show the pointer's position in pixels:
   put it on the middle of each axle (or on the hitch pin), and on the working
   line, and write the numbers down.
4. **Write `machine.json`** with a text editor (Notepad is fine; save it as
   UTF-8). Copy one of the examples above and change the numbers.
5. **Zip the two files**, not the folder they are in: select both, then
   **Send to › Compressed (zipped) folder** on Windows, or **Compress** on a
   Mac.
6. **Import it** and look at it on the map beside the app's own picture. A
   pack that is wrong is refused with a message that says what to change.

## Limits

So that a pack from anyone can be imported safely:

- The zip: at most 5 MB, the two files and no folders. The app reads only
  those two names, and counts the sizes as it unpacks them, so a zip that
  would unpack far larger is refused.
- The picture: a PNG, at most 2048 pixels each way and 4 MB. The app makes a
  new PNG from its pixels only, so nothing else in the file is kept.
- `machine.json`: at most 16 KB, with the fields above only.
- At most 50 packs and 100 MB in all. Nothing in a pack runs: it is a picture
  and a few numbers.

The packs are kept in the app's data folder, in `MachinePictures`, each in a
folder named from the picture and its `machine.json` (the same pack imported
twice is one). A [bug report](/screen/bug-reports/) lists the packs by name,
author and size, never their pictures.

## Sharing

Each operator makes and uses their own for now. A shared folder of packs on
GitHub is planned for later; until then a pack is a file like any other, to
send as one. The full format is in the fork's
[MACHINE_PICTURES.md](https://github.com/renatorgr/AgOpenWeb/blob/implements-extras/Docs/MACHINE_PICTURES.md).
