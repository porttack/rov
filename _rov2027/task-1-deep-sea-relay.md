---
code: "1.2 / 1.3"
label: "Task 1.2 (Scout) and 1.3 (Ranger): Deep Sea Relay"
subtask: "Task 1.2 (Scout) and 1.3 (Ranger): Deep Sea Relay"
title: "Deep Sea Relay: Node, Sensor and Connector"
order: 5
task: 1
classes: [scout, ranger]
slides: /rov2027/deep-sea-relay-slides/
slides_label: "Slides"
subtitle: "The seafloor node, a pressure and tilt sensor and the connector between them, with the Ranger additions (generator and leveling). Pressure and depth, and the arithmetic of turning a bolt. Two printable pages."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/deep-sea-relay-organizer/ }
  - { label: "Worksheet: points, pressure and depth, leveling (2 pages)", url: /rov2027/deep-sea-relay-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written by Claude 2026-12-14 to fill the gap in Task 1: Scout Task 1.2 and Ranger Task 1.3 are the same idea (node, sensor, connector), so one lesson covers both. Task facts are from my reading of the 2027 SCOUT Manual (Task 1.2, printed pp. 22 to 23, list p. 20) and the 2027 RANGER Manual (Task 1.3, printed pp. 31 to 33, leveling pp. 32 to 33). Paraphrased. I did not run tools/check_content.py.
- The Ranger manual lists the task as 125 points but its items add to 120. The sheet and slides use the items. Check the manual.
- Not from the manual and made up: the 30 cm spacing between legs, and the 16 threads to the inch for a 3/8 inch bolt (a standard coarse thread, but the manual gives only the bolt size). The sheet says so on its face.
- Pressure: about 10 kPa for each meter of water is a standard figure, not from the manual.
- Photos: the ROV Jason at a primary node (OOI, public domain, Wikimedia Commons). Two YouTube videos (OOI Regional Cabled Array; ROPOS connector work). I did not watch them, only checked they embed. Please watch before class.
- The Ranger props were redrawn 2026-12-14 from the 2027 Ranger manual's text (the crate's two 1 1/2 inch sensor-port pipes, the connector's two 1/2 inch pipes, the generator cover's handle and rope, the tee atop each leg); the shapes are my guesses. The prop drawings, the layout and the bubble level are ours, from the manual's words, not to scale and not MATE's figures. The Scout sensor and connector were redrawn 2026-12-14 after MATE's 2026 Scout prop instructions for the similar eDNA sensor (a 2 inch body with four small caps, four 10 cm feet, a rope, a holder built from a short 1 inch pipe, a coupling and a reducer bushing, and a T-shaped 1/2 inch connector on 2 m of cable). The 2027 manual does not say the sensor is built that way; that is my guess. The 2026 instructions are in the attic and are CC BY-NC-ND, so I looked at them and drew my own.
- Standards are not on this page and none were checked.
- Nothing here has been tried with students, and no step was run.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

A seafloor observatory needs power and a way to send data home. A node on the bottom does both, and instruments plug into it. Task 1.2 for Scout and 1.3 for Ranger is the underwater version: install a node, install a pressure and tilt sensor, and connect them. Ranger adds a power generator and a leveling job worth 15 points.

**Materials:** a calculator.

<figure>
  <img src="{{ '/assets/img/rov2027/primary-node-jason-ooi.jpg' | relative_url }}" alt="A remotely operated vehicle beside a seafloor primary node with crabs on it" style="max-width: 100%; height: auto;">
  <figcaption>The ROV Jason inspects a primary node on the seafloor. Photo: Ocean Observatories Initiative, public domain, <a href="https://commons.wikimedia.org/wiki/File:The_ROV_Jason_inspects_the_crab-infested_Primary_Node_PN1B_(OOI_286).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/mlV7C7klUV0?rel=0" title="OOI Regional Cabled Array" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>The Regional Cabled Array, embedded from YouTube. If it does not load, skip it.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-deep-sea-scout.svg' | relative_url }}" alt="Drawing of the Scout props: a node frame with a handle and a port, a sensor with a 2 inch body, four small caps on top, four feet and a rope, and a T-shaped connector on a cable" style="max-width: 100%; height: auto;">
  <figcaption>The Scout props. Our drawing from the manual's words and MATE's 2026 instructions for a similar sensor, not to scale; the sensor details are a guess.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-deep-sea-ranger.svg' | relative_url }}" alt="Drawing of the Ranger props: a milk crate node with a handle, a generator with a covered port, a sensor on three legs with a bubble level standing on a mesh platform, and a connector with two pipes on a rope" style="max-width: 100%; height: auto;">
  <figcaption>The Ranger props. Our drawing from the manual's words, not to scale.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/layout-deep-sea.svg' | relative_url }}" alt="A layout of the pool floor with the node square, the sensor square within one meter of it, and the generator" style="max-width: 100%; height: auto;">
  <figcaption>Where things might sit. Our drawing; the layout is a guess.</figcaption>
</figure>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/lMfnwZiPp2s?rel=0" title="ROPOS underwater connector manipulation" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>A research ROV handling an underwater connector, embedded from YouTube. If it does not load, skip it.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/bubble-level-2deg.svg' | relative_url }}" alt="A bubble level with the bubble inside and outside the 2 degree circle" style="max-width: 100%; height: auto;">
  <figcaption>Inside the circle is level enough; outside is not. Our drawing.</figcaption>
</figure>

## The task in the manual

Scout: install the node (10), install the sensor (5) and connect the sensor to the node (5), 20 points in all. ([2027 SCOUT Manual, Task 1.2, pp. 22 to 23](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=23).)

<details class="ranger-box" markdown="1" open>
<summary><span class="rbadge">R</span> Ranger only: the generator and leveling</summary>

Ranger: the same, plus a generator whose cover is removed (5) and a power connector installed (5), and leveling the sensor so the bubble sits completely inside a 2 degree circle (15). ([2027 SCOUT Manual, Task 1.2, pp. 22 to 23](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=23); [2027 RANGER Manual, Task 1.3, pp. 31 to 33](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=32).)

</details>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1. Ranger students also do page 2.
3. Open the answer key below to check your work.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes.

## Learning goals

Students can:

1. Name the three pieces of the task and what each is worth for Scout and for Ranger.
2. Say what counts as installed and what happens to the points if a prop moves.
3. Turn a pressure reading into a depth, and say why the air's pressure is subtracted.
4. (Ranger) Work out how many turns of a bolt level a leg.
5. Choose which step to practice first and say why.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 to 4 | Launch: How does a camera on the seafloor get power and send its pictures home? Then the node photo and the first video | none | none | 8 |
| 5 to 9 | The three pieces: Node, sensor, connector; the Scout and Ranger props; where they sit; the connector video | [Scout pp. 22 to 23](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=23); [Ranger pp. 31 to 33](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=32) | none | 12 |
| 10 and 11 | The points: , then worksheet Part 1 | [Scout p. 20](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=21); [Ranger pp. 24 to 25](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=25) | 20 / 45 | 7 |
| 12 | Pressure and depth: , PAUSE HERE, and worksheet Part 2 | not in the manual (physics) | none | 10 |
| <span class="rbadge">R</span> 13 to 15 | Leveling, Ranger: , PAUSE HERE, and worksheet Part 3 | [Ranger pp. 32 to 33](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=33) | 0 / 15 | 13 |
| 16 and 17 | Plan and exit: and Part 4 | none | none | 5 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Part 1.** Scout total 20. Ranger total 45.

1. Level the sensor, 15 points.
2. The points for the node are lost if it is not installed when time ends, so go back and reinstall it if you can. Check the manual for the exact wording.

**Part 2.** Pressure above air at 0, 1, 2, 3 and 4 m: 0, 10, 20, 30, 40 kPa.

3. 2.5 m.
4. 30 kPa above the air.
5. The air presses on the water too, so a sensor reading includes it. Subtracting it leaves the pressure from the water alone, which is the part that depends on depth.

Exit ticket: open. Example: gives it power and carries its data.

**Part 3.**

6. 30 cm is 300 mm, times 0.035 is about 10.5 mm.
7. 5 mm divided by 1.6 mm a turn is about 3 turns.
8. 8 mm divided by 1.6 mm a turn is 5 turns.
9. Open. A leg can only be raised so far, and moving two legs a little keeps the platform steadier.

**Part 4.** Open. Check that the order is sensible, for example node before sensor, sensor before connector, leveling last.

**Graphic organizer** (in the order of the blanks)

- Part 1. Three pieces: hub, bottom, power, data, plugs, 2, pressure, tilt
- Part 2. The props: orange, 10, milk crate, 20, 4, 10, 3, 30
- Part 3. Where the points are: 10, 10, none, 5, none, 5, 5, 5, 5, 5, none, 15, 20, 45, ROV, pipe, stay
- Part 4. Pressure and depth: 10, 0, 10, 20, 30, 40, 2, air
- Part 5. Leveling (Ranger): 2, bolt, tee, bottom, 1.6

</details>

## Going further

- Build the sensor platform from cardboard and three bolts and level it with a bubble level.
- Time how long the leveling takes, and work out whether 15 points is worth that time.

Sources: [2027 SCOUT Manual, Task 1.2, pp. 22 to 23](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=23); [2027 RANGER Manual, Task 1.3, pp. 31 to 33](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=32). Paraphrased.
