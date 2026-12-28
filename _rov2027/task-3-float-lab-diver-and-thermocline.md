---
code: "3"
label: "Task 3: The Vertical Game"
title: "Float Lab: A Cartesian Diver and a Layered Tank"
order: 3
task: 3
classes: [scout, ranger]
slides: /rov2027/float-lab-slides/
slides_label: "Slides"
subtitle: "Hands-on work: a bottle diver that sinks when you squeeze it, and a tank of warm water floating on cold. Why a float changes volume, and what a thermocline looks like."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/float-lab-organizer/ }
  - { label: "Worksheet: diver and thermocline (1 page)", url: /rov2027/float-lab-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts are plain sections, written so Scout students can do them too (the small R marks that used to flag them were removed 2026-12-14); the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-PS1 density, MS-ESS2-6, MS-ETS1-2 (Scout); HS-ETS1-2 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 3, printed pp. 26 and 29; 2027 RANGER Manual, Task 3, p. 50 (temperature and light every 0.5 m).
- I have NOT run either activity. The Cartesian diver is a standard classroom demonstration; the layered tank is the brief's suggestion. Try both once first: pick a condiment packet that just barely floats.
- 2026-12-27: the pen cap was replaced with a condiment packet, after the University of Hawaii handout linked below. The build steps are Claude's wording.
- Use warm tap water, not hot. Put the tank on a tray.
- Added 2026-12-14: a drawing of the Scout float's size and power limits (2027 SCOUT Manual, Task 3, pp. 26 to 27). It is not a design for a float.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

This is the hands-on companion to [Reading the Water Column]({{ '/rov2027/task-3-reading-the-water-column/' | relative_url }}). The main lesson needs no materials; this one needs a bottle, a tank, warm and cold water and food coloring.

## Materials

- A clear plastic bottle with a cap (about 500 mL), water, a few kinds of unopened condiment packet and a glass to test them in.
- A clear tank or tall jar, cold water with blue food coloring, warm tap water with red food coloring, a spoon, thermometers, a tray.
- For the sensor part: a waterproof temperature sensor on a string and a board to read it.

<figure>
  <img src="{{ '/assets/img/rov2027/argo-float-deploy.jpg' | relative_url }}" alt="An Argo profiling float underwater with a diver beside it" style="max-width: 100%; height: auto;">
  <figcaption>An Argo profiling float during a deployment dive. Photo: Olivier Dugornay / Ifremer, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Plong%C3%A9e_de_d%C3%A9ploiement_d%27un_profileur_Argo_Arvor_(Ifremer_00800-91157_-_52169).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/float-limits-scout.svg' | relative_url }}" alt="The Scout float: a cylinder at most 50 centimeters tall and 18 centimeters across, tethered to the surface power supply" style="max-width: 100%; height: auto;">
  <figcaption>The Scout float's limits. Our drawing from the manual's rules; what goes inside is your design.</figcaption>
</figure>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a clear plastic bottle with a cap, a few condiment packets, a clear glass or jar, warm and cold water, food coloring and a thermometer. If you do not have a thermometer, skip part 2 and use the practice profile in Reading the Water Column. Allow about 40 minutes.

## Make the diver

A packet of ketchup or soy sauce already has a little air sealed inside, so there is nothing to fill or balance.

1. Drop a few packets in a glass of water. Pick one that just barely floats. One that sinks will not work, and one that rides high may be too hard to sink.
2. Push it into the bottle, fill the bottle to the very top and cap it tight.
3. Squeeze, then let go.

Squeezing raises the pressure of the water inside the bottle. That pressure squeezes the air in the packet into less room, so the packet keeps less water out of the way and gets less upward push. It sinks. Going deeper in a pool raises the pressure too. Squeezing fakes depth.

Another version of this activity, with photos: [Cartesian Divers, University of Hawaii](https://www.soest.hawaii.edu/oceanfest/downloads/Cartesian_Divers_(rev.Sept2012).pdf){:target="_blank" rel="noopener"} (PDF).

## Learning goals

Students can:

1. Make a Cartesian diver sink and rise, and say why in terms of volume and density.
2. Build a layer of warm water on cold water and find where the temperature changes fastest.
3. Say what the experiment has to do with a profiling float.
4. Record temperature against depth with a sensor on a string.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 | Launch: A real float changes its volume, not its mass | none | none | 5 |
| 2 and 3 | Cartesian diver: Put a condiment packet in a full bottle, cap it and squeeze | not in the manual | none | 15 |
| 4 and 5 | Thermocline tank: Cold blue water in the bottom | not in the manual | none | 20 |
| 6 | Going further | not in the manual | none | 15 |
| 7 | Points: Where Task 3's points are | [Scout pp. 26 to 31](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27); [Ranger pp. 46 to 53](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=47) | 50 / 70 | 2 |
| 8 | Exit ticket | none | none | 3 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Worksheet**

1. The diver sinks when you squeeze and rises when you let go.
2. The bubble gets smaller when you squeeze.
3. Squeezing raises the pressure, which shrinks the bubble, so the diver displaces less water. Its mass has not changed, so it is denser than the water and sinks. A float does the same with oil: it changes volume, not mass.
4. The tank readings are the students' own. Expect the biggest change between two neighboring readings near the interface between the layers.
5. The colors stay mostly separate where the layers meet, which shows that warm and cold water do not mix quickly. If they mixed, the pour was too fast.

**Graphic organizer** (in the order of the blanks)

- Part 1. A Cartesian diver: water, air, smaller, denser, sinks
- Part 2. Build a thermocline: cold, warm, five, , 
- Part 3. Hook a sensor to a Pico, and the points: 5, 5, none, 5, 15, 10, Pico

</details>

## Going further

- Real floats: the [Profiling Float slides](https://learn.porttack.com/cs50-psets/float-profile-slides/) (slides 1 to 10 are the story, no coding) show a map of about 4,000 of them and videos.
- Lower the sensor on a string a few centimeters at a time and plot the readings. Compare your graph with the practice profile in Reading the Water Column.
- Chill the bottom layer with ice before the warm water goes in. Does the thermocline get sharper?
- Ranger: the float reports every 0.5 m on the way up, not on the way down. Why might it be better to measure while rising?

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 3, pp. 26 and 29](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=27). [2027 RANGER Manual, Task 3, p. 50](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=51). Paraphrased. Float photo: Olivier Dugornay / Ifremer, CC BY 4.0, via Wikimedia Commons.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
