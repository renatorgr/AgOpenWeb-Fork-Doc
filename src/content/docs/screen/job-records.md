---
title: Job report and treatment record
description: What a job's work was, counted while it was open, and the record of a spraying kept with the job.
sidebar:
  order: 3
---

:::note[Next beta]
<!-- next-beta #763 -->

Not in the beta of 24 December 2026: both come with the next one.
:::

In **Fields and Jobs**, pick a field and one of its jobs. Two buttons under
**Resume Job** open what this fork keeps with that job: **Job Report** and
**Treatment Record**. The official app has neither.

![Fields and Jobs on the Demo field with the job Fungicide 2 picked: under Resume Job, Start New Job and Delete Job there are two more buttons, Job Report and Treatment Record](./img/job-report-button.png)

## Job Report

![The Job Report of a spraying job in the simulator: Ground worked 1.02 ha, Work time 0:11, Pace 5.6 ha/h, Driven 1.45 km, U-turns 6, RTK fixed 100 %, AutoSteer on 96 %, AutoSteer off 1 times, and under Why AutoSteer went off: By the operator, × 1. At the bottom the button Save to the Job's Folder](./img/job-report.png)

_From the simulator at 10x. Work time counts the simulator's time and Moving
the real one, so here the two are far apart._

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
  opened again. A job done before this beta has only what the app already kept.
- **Save to the Job's Folder** writes the same as text, in `report.txt` beside
  the job's other files, to keep or to send on.

## Treatment Record

What was sprayed, on what and by whom, kept in the job.

![The Treatment Record of a made-up job: date, crop Winter wheat, against Leaf rust, two example products with dose, unit and safety interval, and under each one how much was used. Ground treated says 1.02 measured, Spray used 205 L, Planned 200 L/ha, and a line says 201 L/ha applied, harvest from 2027-01-29. Then who applied it, the sprayer and notes](./img/treatment-record.png)

1. Fill in the crop and what the treatment is against.
2. Add each product, up to 6: name, registration number, active substance, dose
   and its unit, safety interval in days.
3. Fill in the planned L/ha, who applied it and with which sprayer.
4. **Save the Record**.

The app works out the rest as you type:

- **Ground treated** is the ground covered on the map, and **Spray used** is
  what the sprayer module counted. Type over them when they are not right, or
  when there is no module.
- How much of each product was used, the L/ha really applied, and the first day
  to harvest.

A new job starts from the last record of the same field, marked _Not saved yet_,
so the same products are not typed twice. A box with something that is not a
number turns red, and nothing is saved until it is put right.

Saving writes two files:

- `treatment.txt` in the job's folder;
- `Treatments/treatments_<year>.csv` in the data folder: all the treatments of
  the year in one table, a row for each product, to open in a spreadsheet.

A bug report never takes this record with it, as it has a name and a card
number in it.

:::caution[Not an official form]
It is a help to keep the record. What has to be written down, and in which
form, depends on your country: check it against the form your authority or
adviser uses.
:::
