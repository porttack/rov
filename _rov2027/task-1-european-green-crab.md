---
code: "1.1"
label: "Task 1.1: The Seagrass Field Championship"
subtask: "Task 1.1: The Seagrass Field Championship"
title: "European Green Crab: Food Webs and Traps"
order: 3
task: 1
classes: [scout, ranger]
slides: /rov2027/crab-slides/
slides_label: "Slides"
subtitle: "How an invader changes an eelgrass bed, what trapping does about it, and how to swap a trap with an ROV. A food web sheet, and a Ranger toy model of growth and trapping."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/crab-organizer/ }
  - { label: "Worksheet: food web, then Ranger model (2 pages)", url: /rov2027/crab-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written from a brief another Claude drafted (2026-12-13). I checked every task fact against the 2027 SCOUT Manual and the RANGER task data in ranger2027-src, and cited printed pages, not PDF indexes. I did not run tools/check_content.py on this page.
- The brief said the state had removed "well over 400,000" green crabs. The 2027 SCOUT Manual, p. 11, says more than 2 million as of June 30, 2026. I used the manual.
- Everything in the slides, worksheets and this page is Claude's wording and Claude's made-up numbers. None of the numbers are measurements. Please read the speaker notes and the answer key before you use them.
- Going-further parts are plain sections, written so Scout students can do them too (the small R marks that used to flag them were removed 2026-12-14); the Print page 1 only button is there for short sessions.
- Photos come from Wikimedia Commons and are licensed CC BY 4.0 (credits are in the captions and in the notes at the end of the page). The drawings of props and areas are ours, from the manual's words, and are not to scale; they do not copy the manual's figures.
- NGSS and California CS standards are NOT on this page. The brief suggested codes; I did not verify any of them. Suggested, unverified: MS-LS2-2, MS-LS2-4 (Scout); HS-LS2-2, HS-LS2-7 (Ranger). Pull the verbatim text before anyone cites them.
- Slides were viewed in headless Chrome (a few slides each). Worksheets were printed to PDF to check they are two pages. Nothing has been tried with students, and none of the lab steps were run.
- Sources: 2027 SCOUT Manual, Task 1.1 (Into the Net), printed pp. 21 to 22, background p. 11. 2027 RANGER Manual, Task 1.1, p. 28.
- The food web is simplified on purpose. I did not check it against a source for a Puget Sound bed; the arrows are the ones the manual's background supports (crabs eat native invertebrates and damage eelgrass) plus ordinary ecology (clams filter plankton, small fish shelter in eelgrass). Check them with a biologist if a judge might ask.
- The model in the Ranger section uses made-up numbers (r = 0.5, 100 crabs). It is not about real crabs.
- Added 2026-12-14: two more crab photos (Wikimedia Commons; licences read from Commons that day), a YouTube video (CBC News NL; not watched by me, only checked that it can be embedded), and three drawings of the trap swap and what counts (ours, from the manual's description, not to scale), plus a simulator screenshot (the simulator's trap is a guess). The trap weight in the trap drawing now says 10 N for Scout and 15 N for Ranger, which is what the two manuals say. The deck went from 16 to 21 slides, so the slide numbers below changed.
- Redrawn 2026-12-14: the crab trap is now a cube of 1/2 inch pipe with corner fittings, green mesh on every face and a U-bolt in the middle of the top. The manual gives no size for the trap; about 30 cm is my guess from the 40 cm yellow square. MATE's 2026 Scout props had no crab trap, so this is from the manual's words only.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

The invasive European green crab is why Task 1 has a crab trap in it. It eats young shellfish and damages eelgrass, so it links straight back to the seagrass lesson.

**Materials:** a calculator or spreadsheet. Python for the last part of page 2.

<figure>
  <img src="{{ '/assets/img/rov2027/green-crab.jpg' | relative_url }}" alt="A green crab seen from above on wet sand" style="max-width: 100%; height: auto;">
  <figcaption>A European green crab (<em>Carcinus maenas</em>). Photo: Ian Manning, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Carcinus_maenas_117608202.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<div class="fig-row">
<figure>
  <img src="{{ '/assets/img/rov2027/crab-adult-hillewaert.jpg' | relative_url }}" alt="An adult green crab on a black background, seen from above, with one claw raised" style="max-width: 100%; height: auto;">
  <figcaption>An adult, from the Belgian coast. Photo: Hans Hillewaert, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Carcinus_maenas.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>
<figure>
  <img src="{{ '/assets/img/rov2027/crab-juvenile-hand.jpg' | relative_url }}" alt="A small crab on a fingertip, seen from above" style="max-width: 100%; height: auto;">
  <figcaption>A small one on someone's skin. Photo: Ian Manning, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Carcinus_maenas_174344087.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>
</div>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/LV-ZeeZad4w?rel=0" title="Green crabs and eelgrass (CBC News Newfoundland and Labrador)" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>A news video from CBC News Newfoundland and Labrador about eelgrass and green crabs, embedded from YouTube. It is probably about Newfoundland, not the Pacific Northwest. If it does not load, skip it.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-crab-trap.svg' | relative_url }}" alt="A crab trap: a pipe frame covered in green mesh with a U-bolt on top" style="max-width: 100%; height: auto;">
  <figcaption>The crab trap. Our drawing from the manual's description; the manual's size is not in this section, so none is claimed.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/layout-task-1-1.svg' | relative_url }}" alt="Top-down sketch of the pool deck and the squares on the bottom, with the yellow square holding the old crab trap" style="max-width: 100%; height: auto;">
  <figcaption>The area, as a top-down sketch. The squares are to scale with each other; where they sit in the pool is not.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/crab-trap-swap.svg' | relative_url }}" alt="Three side views: the old trap sits in the yellow square on the bottom; the ROV lifts it to the pool deck; the ROV sets the new trap upright in the square" style="max-width: 100%; height: auto;">
  <figcaption>One way to swap the traps. Our drawing from the manual's description; the manual does not say how to carry the trap. Not to scale.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/crab-trap-placement.svg' | relative_url }}" alt="Three top-down views of the yellow square: a trap completely inside counts; a trap over the pipe does not; a trap still touching the ROV does not" style="max-width: 100%; height: auto;">
  <figcaption>What counts as deployed, from the manual's definition: upright, completely inside the yellow pipe, and no longer touching the ROV. Our drawing, not to scale.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/sim-task-1-1.jpg' | relative_url }}" alt="A view into a practice pool: a white PVC frame ROV, colored squares on the floor, and a small dark trap in a pale square" style="max-width: 100%; height: auto;">
  <figcaption>The same area in our <a href="https://rovsim.porttack.com/app/?mission=scout2027beta&amp;labels=on">practice simulator</a>. The simulator's trap is a plain can, not the mesh box, and the layout is our guess.</figcaption>
</figure>

## The task in the manual

**Both classes.** Deploy a new crab trap upright and completely inside a 40 cm yellow square, 5 points, and return the old trap to the pool deck, 5 points. The traps are identical (half inch PVC, green mesh, a U-bolt on top as the carrying point) and each weighs under 10 N in water. ([2027 SCOUT Manual, Task 1.1, pp. 21 to 22](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=22); [2027 RANGER Manual, Task 1.1, p. 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=29).)

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do page 1.
3. Open the answer key below to check your own work. Where the lab asks for your own measurements, the key tells you what pattern to expect, not exact numbers.
4. Tell your teacher one thing that surprised you.

You need a pencil and the worksheet. Allow about 25 minutes for page 1. Page 2 goes further: it needs a calculator or Python, and about 25 more minutes.

## Learning goals

Students can:

1. Follow arrows in a food web to predict what happens when one species is added.
2. Describe what the green crab does to young shellfish, eelgrass and the animals that depend on eelgrass.
3. Say why trapping is the main tool and why it has to be sustained.
4. Name something that could go wrong in a trap swap and one thing the ROV can do about it.

5. Run a simple growth-and-removal model and find the trapping rate that holds the population steady.
6. Say what the model leaves out.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 and 2 | Launch: A new animal arrives and nothing eats it | none | none | 5 |
| 3 to 5 | The crab: : the photo, a big one and a small one, and a short video | [Scout p. 11](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=12) (background) | none | 8 |
| 6 and 7 | Food web: and worksheet page 1, parts 1 to 6 | not in the manual | none | 15 |
| 8 | The response: More than 50 partners, traps on the coast and in the Salish Sea, and more than 2 million crabs removed as of June 30, 2026 ([2027... | [Scout p. 11](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=12) | none | 5 |
| 9 to 15 | The trap swap: , then question 7 on the sheet | [Scout pp. 21 to 22](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=22); [Ranger p. 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=29) | 10 / 10 (deploy 5, return 5) | 15 |
| 16 to 19 | Going further: and page 2 | not in the manual (a toy model) | none | 30 |
| 20 | Points: Where Into the Net's points are | [Scout p. 20](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=21); [Ranger pp. 24 to 25](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=25) | 10 / 10 | 2 |
| 21 | Exit ticket | none | none | 3 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Worksheet, page 1**

1. Arrows: plankton to clams; eelgrass to small fish (dashed, shelter); young clams to green crab; eelgrass to green crab (wavy, damaged by).
2. Triple the crabs: young clams go down (more eaten). Eelgrass goes down (more digging). Small fish go down because they lose the eelgrass they hide in.
3. The small fish take two steps: crab to eelgrass, then eelgrass to fish.
4. Open. Reasonable risks: the trap swings and tips over, it gets knocked out of the square, the mesh snags. Reasonable ROV answers include several ways to hold a U-bolt (a hook, a claw, a loop of rope), approaching from above, and a slow approach.

**Worksheet, page 2**

| Cycle | f = 0 | f = 0.2 | f = 0.4 |
|---|---|---|---|
| 0 | 100 | 100 | 100 |
| 1 | 150 | 120 | 90 |
| 2 | 225 | 144 | 81 |
| 3 | 338 | 173 | 73 |
| 4 | 506 | 207 | 66 |
| 5 | 759 | 249 | 59 |

1. f = 0 and f = 0.2 keep growing. f = 0.4 shrinks.
2. (1 + 0.5)(1 - f) = 1, so 1 - f = 2/3 and f = 1/3, about 0.33.
3. 100 &times; 1.5 &times; (2/3) = 100. It holds steady.
4. With f = 0.1 the factor is 1.35 per cycle, and the population first passes 1000 on cycle 8.
5. Open. Examples: crabs arrive from outside the trapped area (trapping looks better than reality or worse, depending on the source); traps catch some places more than others (worse); growth is not the same every cycle (either way).

**Graphic organizer** (in the order of the blanks)

- Part 1. A new animal arrives: clams, eelgrass, web
- Part 2. The food web: down, down, down
- Part 3. Trap them and take them out: 50, 2, going
- Part 4. Into the Net: 5, 5, 10, upright, pipe, U-bolt
- Part 5. Growth, then trapping (Ranger): 150, 120, 90, shrink, 1/3

</details>

## Going further: the toy model

The rule is next = now &times; (1 + r) &times; (1 - f). It is made up on purpose, so students can see the shape of the answer: growth is multiplied, so a trapping rate has to beat the growth rate, not just reduce the count. The tipping point is f = r / (1 + r). This is also a lesson in what a model can and cannot say. It says a fraction removed each cycle has a threshold. It does not say what real trapping effort that is.

## Going further

- Put the model in a spreadsheet and chart three trapping rates with a slider for f.
- Change the model so that trapping removes a fixed number of crabs, not a fraction. What changes?
- Ranger: add a column for crabs arriving from outside each cycle. How does that move the threshold?

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 1.1, pp. 11 and 21 to 22](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=12). [2027 RANGER Manual, Task 1.1, p. 28](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=29). Paraphrased. Crab photo: Ian Manning, CC BY 4.0, via Wikimedia Commons.

The manuals: [2027 SCOUT Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), [2027 RANGER Manual (PDF)](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf). Page links above go to the printed page named, and open at that page of the PDF.
