---
title: Job report and treatment record
description: What a job's work was, counted while it was open, and the record of a spraying kept with the job.
sidebar:
  order: 3
---

In **Fields and Jobs**, pick a field and one of its jobs. Two buttons under
**Resume Job** open what this fork keeps with that job: **Job Report** and
**Treatment Record**. The official app has neither.

![Fields and Jobs on the Demo field with the job Fungicide 2 picked: under Resume Job, Start New Job and Delete Job there are two more buttons, Job Report and Treatment Record](./img/job-report-button.png)

## Job Report

![The Job Report of a spraying job in the simulator: Ground worked 1.02 ha, Work time 0:11, Pace 5.6 ha/h, Driven 1.45 km, U-turns 6, RTK fixed 100 %, AutoSteer on 99 %, AutoSteer off 1 time, and under Why AutoSteer went off: By the operator, × 1. At the bottom the button Save to the Job's Folder](./img/job-report.png)

| Row                                   | What it says                                                                                                    |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Ground worked, Ground covered now     | All the ground worked, and what is painted on the map                                                           |
| Work time, With a section on, Pace    | As on the [field data card](/screen/screen-extras/#the-field-data-card)                                         |
| Driven, U-turns, Moving               | The distance, the turns made by the app, and the time above 1 km/h                                              |
| RTK fixed, RTK float, AutoSteer on    | How much of the time moving                                                                                     |
| AutoSteer off, Why AutoSteer went off | How many times, and the reason the app gave each time. With none given, it was the operator who switched it off |
| NTRIP lost                            | How many times the corrections stopped coming                                                                   |
| Work switch                           | How often it changed, and how often it was lifted for under 2 s while moving: a sensor that lets go             |
| Sprayer litres                        | The litres the [sprayer module](/modules/sprayer/) counted, when there is one                                   |
| First and last move                   | When the work started and ended                                                                                 |

- It counts while the job is open, and goes on from there when the job is
  opened again. A job worked with an older version has only what it kept.
- **Save to the Job's Folder** writes the same as text, in `report.txt` beside
  the job's other files, to keep or to send on.

## Treatment Record

What was sprayed, where, on what and by whom, kept in the job.

:::note[Next beta]
<!-- next-beta #821 -->

The beta of 28 December 2026 has a shorter record: no start time, no EPPO
code, no growth stage, nothing under **Where**, and no seller for a product.
:::

![The Treatment Record of a made-up job, saved. Type of use: treatment of surfaces (a field). Boxes for the date, the start time 09:30, the crop Winter wheat, its EPPO code TRZAX, growth stage 37 and against Leaf rust. Under Where: Example farm and two parcel numbers. Then two example products, each with registration number, dose, unit, safety interval, active substance, where it was bought and the seller's licence, and a line with how much was used and the rate for each hectare. Ground treated says 1.02 measured, Spray used 205 L, Planned 200 L/ha, and a line says 201 L/ha applied, harvest from 2027-02-01. Then who applied it, the sprayer and notes](./img/treatment-record.png)

_With made-up names and numbers. The line under the parcel numbers, with the
field's position, is left out of this picture._

1. Check the date and the start time (the job's own, until you change it). Fill
   in the crop, its **EPPO code**, the **growth stage** and what the treatment
   is against.
2. Under **Where**, fill in the farm or company and the parcel numbers.
3. Add each product, up to 6: name, registration number, active substance, dose
   and its unit, safety interval in days, where it was bought and the seller's
   licence.
4. Fill in the planned L/ha, who applied it and with which sprayer.
5. **Save the Record**.

Two of the boxes take a code:

- **Crop's EPPO code** is the short code each crop has in Europe, as `TRZAX`
  for winter wheat. The box offers 21 crops, and any other code of 5 or 6
  letters and numbers can be typed.
- **Growth stage (BBCH)** is a number of 2 or 3 digits, as `37`, or a range.

The app works out the rest as you type:

- **Ground treated** is the ground covered on the map, and **Spray used** is
  what the sprayer module counted. Type over them when they are not right, or
  when there is no module.
- How much of each product was used and its rate for each hectare, always in L
  or kg, the L/ha really applied, and the first day to harvest.
- **Location**: the latitude and longitude of a point inside the field's
  boundary. A field with no boundary has none, so give the parcel numbers.

A new job starts from the last record of the same field, marked _Not saved yet_,
so the same products are not typed twice. The start time and the growth stage
are not copied: they are the new treatment's own.

A box that is not filled in right (a number, the time, the EPPO code or the
growth stage) turns red. The app then says _Not saved: a box in red is not
filled in right_, and keeps nothing until it is put right.

Saving writes two files:

- `treatment.txt` in the job's folder;
- `Treatments/treatments_<year>.csv` in the data folder: all the treatments of
  the year in one table, a row for each product, to open in a spreadsheet. The
  columns have English names and are the same in every country.

The record has a name, a card number and the field's position in it, so a bug
report never takes it, and neither does the
[day's work sent to a shared folder](/screen/bug-reports/#the-days-work-in-a-shared-folder).

### What the European Union asks for

Since 1 January 2026,
[Regulation (EU) 2023/564](https://eur-lex.europa.eu/eli/reg_impl/2023/564/oj)
says what a professional user writes down for each treatment, and that it is
kept in an electronic file a computer can read. A country may put the
electronic part off
[until 1 January 2027](https://eur-lex.europa.eu/eli/reg_impl/2025/2203/oj). The
boxes of this record follow that list for a treatment in a field. It does not
cover seed treatment or closed spaces such as greenhouses and stores.

:::caution[Not an official form]
It is a help to keep the record. Your country can ask for more, or for its own
form: check it against what your authority or adviser uses. The app does not
send the record to anybody.
:::
