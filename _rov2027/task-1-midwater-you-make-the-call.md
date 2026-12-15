---
code: "1.2"
label: "Task 1.2 (Ranger): Mid-water Play by Play"
subtask: "Task 1.2 (Ranger): Mid-water Play by Play"
title: "You Make the Call: Finding Species in Midwater Video"
order: 4
task: 1
classes: [ranger]
slides: /rov2027/midwater-slides/
slides_label: "Slides"
subtitle: "A Ranger task that Scouts can learn from: build the first-seen and last-seen table from a log, then grade a program's calls against a person's with true and false positives. Two printable pages."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/midwater-organizer/ }
  - { label: "Worksheet: build the table, then grade the program (2 pages)", url: /rov2027/midwater-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts are plain sections, written so Scout students can do them too (the small R marks that used to flag them were removed 2026-12-14); the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: HS-ETS1-2, CA CS 9-12 data and modeling (codes not looked up). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- This is a Ranger task. The 2027 SCOUT Manual's Task 1 has no midwater task; I read its task list. The table and the checking idea are data skills Scout students can learn too, which is why the lesson is not walled off. Source: 2027 RANGER Manual, Task 1.2, printed pp. 29 to 30 (task items from the data in ranger2027-src).
- The log, the species and the 12 clips are made up. Species A and B are invented. I do not have MATE's video; their practice videos are on the Ranger class page (materovcompetition.org/ranger), so link there, do not copy.
- I did not check how the manual wants a species that leaves and returns to be tabled. The sheet treats first and last seen overall. Check p. 30.
- The manual has a note about AI. I did not re-read it for this lesson. Check it before anyone uses a trained model in the species program. The district filter blocks AI tools on student devices; do not plan a workaround. Rule-based programs are fine to start with and are easier to explain in the 5 point write-up.
- Added 2026-12-14: pictures (vampire squid, siphonophore, marine snow; Wikimedia Commons, licences read from Commons that day), two MBARI videos from YouTube (not watched by me, only checked that they can be embedded; the second is chosen from its title), and a drawing of the screen and table (ours; only the 16 to 23 second example is the manual's). The deck went from 12 to 17 slides and the times grew by about 7 minutes, so the slide numbers and times below changed.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

The midwater task is the one place in Task 1 where the program matters more than the vehicle. Ranger teams mark every species of interest in a 45 second video and make a table of the first and last time each is seen. A program that does it autonomously scores 20 points, a person doing it by hand 10, and a written explanation of the program is worth 5. This lesson is about how you would know if your program is any good.

**Materials:** a calculator, and MATE's midwater practice videos on the [Ranger class page](https://materovcompetition.org/ranger) (link to them; do not copy).

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/Aqyk30L3E1A?rel=0" title="The remarkable animals of the deep midwater (MBARI)" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>The midwater, from MBARI (Monterey Bay Aquarium Research Institute), embedded from YouTube. If it does not load, skip it.</figcaption>
</figure>

<div class="fig-row">
<figure>
  <img src="{{ '/assets/img/rov2027/midwater-vampire-squid.jpg' | relative_url }}" alt="A young vampire squid in dark blue water with small white particles around it" style="max-width: 100%; height: auto;">
  <figcaption>A young vampire squid among white particles. Monterey Bay National Marine Sanctuary, public domain, <a href="https://commons.wikimedia.org/wiki/File:MBNMS_juvenile_vampire_squid_(49041024167).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>
<figure>
  <img src="{{ '/assets/img/rov2027/midwater-siphonophore.jpg' | relative_url }}" alt="An orange siphonophore with a long fringed body in black water" style="max-width: 100%; height: auto;">
  <figcaption>A siphonophore eating a lanternfish. Photo: C. Anela Choy, Steven H. D. Haddock and Bruce H. Robison, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Physonect_siphonophore_feeding_on_a_lanternfish.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>
<figure>
  <img src="{{ '/assets/img/rov2027/midwater-jelly.jpg' | relative_url }}" alt="A transparent jellyfish with long tentacles in dark blue water" style="max-width: 100%; height: auto;">
  <figcaption>A jellyfish (<em>Halitrephes maasi</em>) at about 1,200 m. NOAA Office of Ocean Exploration and Research, public domain.</figcaption>
</figure>
</div>

<figure>
  <img src="{{ '/assets/img/rov2027/marine-snow-noaa.jpg' | relative_url }}" alt="Blue water with many small white streaks, which are particles of marine snow drifting past a moving camera" style="max-width: 100%; height: auto;">
  <figcaption>Marine snow, the white specks: bits of dead matter that sink through the water. The manual says not to box them. Photo: NOAA National Ocean Service, public domain, <a href="https://commons.wikimedia.org/wiki/File:Marinesnow-splash.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/midwater-screen-and-table.svg' | relative_url }}" alt="A mock video screen with white specks of marine snow, two animals in green boxes and one possible animal in a yellow box, next to a table of first and last seen times" style="max-width: 100%; height: auto;">
  <figcaption>What the video and the table might look like. Our drawing; only the 16 to 23 second example comes from the manual. Not MATE's video.</figcaption>
</figure>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/jwt_JU3lhSo?rel=0" title="Automating a 20-year survey of deep-sea animals (MBARI)" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>Another MBARI video, embedded from YouTube, about automating a survey of deep-sea animals. If it does not load, skip it.</figcaption>
</figure>

## The task in the manual

The team gets a video, marks every species of interest, and makes an annotated table with the first and last time each is seen. Autonomous program 20 points, manual spreadsheet 10. The program explanation is submitted before the event and a printed copy goes to the station, 5 points. ([2027 RANGER Manual, Task 1.2, pp. 29 to 30](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=30).)

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes for both pages.

## Learning goals

Students can:

1. Build a first-seen and last-seen table from a log of sightings.
2. Write a rule a camera could follow to tell two species apart.
3. Classify a program's calls as true positive, false positive, false negative or true negative against a person's calls.
4. Compute precision and recall, and say which mistake matters more for this task.
5. Say what belongs in the written explanation of a program.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 to 3 | Launch: How would you count animals in a video of open water? Let them invent the table, then play the MBARI video | none | none | 8 |
| 4 to 7 | The task: : three midwater animals, marine snow, then marking every species of interest and first seen, last seen | [Ranger pp. 29 to 30](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=30) | 0 / 25 (write-up 5, program 20; by hand 10) | 8 |
| 8 and 9 | Table from a log: and worksheet page 1 | not in the manual (a made-up log) | none | 15 |
| 10 and 11 | Rules and classifiers: The second video, then a program decides with rules | not in the manual | none | 12 |
| 12 and 13 | Grading a program: and page 2 | not in the manual | none | 15 |
| 14 | Which mistake costs more | not in the manual | none | 5 |
| 15 to 17 | The write-up, points and exit ticket: Slide 16 shows where Task 1.2's points are | [Ranger pp. 29 to 30](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=30) | 0 / 5 for the write-up | 7 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Page 1**

| Species | First seen | Last seen |
|---|---|---|
| A | 4 s | 33 s |
| B | 12 s | 42 s |

1. Open. One row for the species, showing the first and the last time, is what the sheet assumes. Note the gap in the notes. Check p. 30 of the manual for how a judge wants it.
2. Seconds seen: A is 10, B is 9.
3. The frame number or time of the first frame where it was seen, and the most recent frame where it was seen.
4. Open. Examples: B is smaller, A is brighter, B moves faster across the frame.

**Page 2**

Clips by number, person then program: TP for clips 1, 2, 6, 9 and 11. FP for clips 5 and 10. FN for clip 4. TN for clips 3, 7, 8 and 12.

1. TP 5, FP 2, FN 1, TN 4.
2. Precision = 5 / 7, about 0.71.
3. Recall = 5 / 6, about 0.83.
4. Open. For a table that must list every species, a false negative leaves a row out, so recall is the one to raise first. A false positive adds a wrong row, so a judge who checks the table will care about that too.
5. What goes in (the video), the rule that decides, how it was tested, and what it gets wrong.

**Graphic organizer** (in the order of the blanks)

- Part 1. The midwater: bottom, sinking, species
- Part 2. First seen, last seen: first, last, 20, 10, 5
- Part 3. Rules: movement, classifier
- Part 4. Four ways to be right or wrong: true positive, false negative, false positive, true negative
- Part 5. Grade the program: FP, FN, wrong, out, rule, tested

</details>

## Going further

- Try a different rule on the same 12 clips. Does it raise recall and lower precision? That tradeoff is the whole story.
- Run the same check on a short clip of MATE's practice video by hand, then try two or three different approaches (your eye, a brightness rule, a motion rule, something else) and compare how each does.
- Write the 5 point explanation for the program as a one page document and have a partner try to follow it.

Sources: [2027 RANGER Manual, MATE ROV Competition, Task 1.2, pp. 29 to 30](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=30). Paraphrased.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
