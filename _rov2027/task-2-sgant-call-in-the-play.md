---
code: "2.4 / 2.5"
label: "Task 2.4 (Scout) and 2.5 (Ranger): Call in the Play"
subtask: "Task 2.4 (Scout) and 2.5 (Ranger): Call in the Play"
title: "Call in the Play: Install the SGANT"
order: 5
task: 2
classes: [scout, ranger]
slides: /rov2027/sgant-slides/
slides_label: "Slides"
subtitle: "Install a space-to-ground antenna in a port and keep it there. Scout earns 10 points. Ranger earns 10 and 5 more for connecting the power and communications link. Scoring, fit and slack arithmetic, and a plan. Two printable pages."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/sgant-organizer/ }
  - { label: "Worksheet: scores, the slot, the cable (2 pages)", url: /rov2027/sgant-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written by Claude 2026-12-14. Task facts are from my reading of the 2027 SCOUT Manual (Task 2.4, printed pp. 25 to 26) and the 2027 RANGER Manual (Task 2.5, printed p. 43). Paraphrased. I did not run tools/check_content.py.
- The manual says installed is the base "inserted through, and located below, the slot". It does not say the base is turned crosswise. The slot-lock drawing and Part 2 of the sheet assume it is; that is my idea of how it would stay, and the sizes (slot 3 by 25 cm, section 20 cm) are made up. Check how your real port is built.
- Also made up: the distances in Part 3 (the link's port at 70 cm and at 1.2 m). The outside width of 1/2 inch PVC (2.1 cm) is the standard size, not from the manual.
- Photo: NASA Johnson Space Center, public domain (Wikimedia Commons; licence read today); it shows a spacewalk to disconnect the failed antenna, not the new one going in. One YouTube video (NASA, 'NASA Spacewalk to Replace Space Station Antenna'). I did not watch it, only checked that it embeds, and I do not know which spacewalk it shows (the search also turned up one from December 2021). The slide bullets come from its title. Please watch it before class.
- The drawings (Ranger props, slot lock) are ours, and the Scout props drawing was made earlier for the Task 2 summary; none is to scale.
- Standards are not on this page and none were checked. Nothing here has been tried with students, and no step was run.
- Redrawn 2026-12-14 from the 2027 RANGER Manual text only (no 2026 recipe exists for this prop): the Ranger SGANT has a bucket-lid dish on a 1 inch mast, a corrugated plastic piece, a base of two 1/2 inch sections and the link on its 1 m cable; the port has a slot and a 1 1/4 inch link port. Shapes and sizes are my guesses.
- Scout SGANT and port redrawn 2026-12-14: a 2 gallon bucket-lid dish on a 1/2 inch pipe with a 1/2 inch pipe section as its base, and a corrugated sheet in a 1/2 inch frame with a slot. From the Scout manual's words only; the sizes are my guesses.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

Antennas are how a spacecraft phones home. When one fails, somebody has to swap it, and outside the station that means a spacewalk or a robot. Task 2.4 for Scout and 2.5 for Ranger is a pool version: install a new antenna in a port and keep it there. Ranger also has a power and communications link to plug in.

**Materials:** a calculator.

<figure>
  <img src="{{ '/assets/img/rov2027/sgant-spacewalk-nasa.jpg' | relative_url }}" alt="Two astronauts in white spacesuits working on the busy metal truss of the space station" style="max-width: 100%; height: auto;">
  <figcaption>Astronauts working on a failed space-to-ground antenna, August 2026. NASA Johnson Space Center, public domain, <a href="https://commons.wikimedia.org/wiki/File:Astronauts_Anil_Menon_and_Sophie_Adenot_conduct_a_spacewalk_to_disconnect_a_failed_space-to-ground_antenna_(iss075e0011437).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/ScAtmwgIXwU?rel=0" title="NASA Spacewalk to Replace Space Station Antenna" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>A NASA spacewalk to replace a station antenna, embedded from YouTube. If it does not load, skip it.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-sgant.svg' | relative_url }}" alt="A bucket lid dish on a pipe with a cross piece at the base, and a corrugated sheet with a slot" style="max-width: 100%; height: auto;">
  <figcaption>The Scout SGANT and its port. Our drawing from the manual's words; shapes and sizes are guesses.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-sgant-ranger.svg' | relative_url }}" alt="A bucket lid dish on a pipe with two base sections and a cable to a pipe link, and a corrugated sheet port with a slot and a 1 and 1/4 inch pipe" style="max-width: 100%; height: auto;">
  <figcaption>The Ranger SGANT, its link and its port. Our drawing from the manual's words; shapes and sizes are guesses.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/sgant-slot-lock.svg' | relative_url }}" alt="Top view of a slot: a pipe lined up with the slot goes through, then turns crosswise below the sheet" style="max-width: 100%; height: auto;">
  <figcaption>How a slot could lock the base in place. Our drawing; the manual does not say the base is turned.</figcaption>
</figure>

## The task in the manual

Scout: install the SGANT (1/2 inch PVC and a 2 gallon bucket lid) into a port made of 1/2 inch PVC and corrugated plastic by putting a section of 1/2 inch pipe through a slot in the sheet. The SGANT must be off the vehicle and through, and below, the slot, and stay there for the whole run: 10 points. If it comes out the points are lost, and can be earned again by installing it again. It weighs under 10 N in water. ([2027 SCOUT Manual, Task 2.4, pp. 25 to 26](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=26).)

<details class="ranger-box" markdown="1" open>
<summary><span class="rbadge">R</span> Ranger only: the bigger SGANT and the link</summary>

Ranger: the same, but the SGANT is bigger (it has a 5 gallon bucket lid) and two sections of 1/2 inch pipe go through the slot (10 points). Then connect its power and communications link, a 1/2 inch pipe on a 1 meter cable, into a 1 1/4 inch PVC port on the base (5 points). The link must stay in too. ([2027 RANGER Manual, Task 2.5, p. 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=43).)

</details>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet. Scouts do Part 1 (runs A and B), Part 2 and Part 4. Ranger students do all of it.
3. Open the answer key below to check your work.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes.

## Learning goals

Students can:

1. Say what each class earns in this task and what happens when a piece comes out.
2. Work out how much room a pipe has in a slot.
3. Work out how much cable is left over, and whether a link can reach its port.
4. Say what on a vehicle could pull a piece back out.
5. Choose how to hold the SGANT and what to practice first.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 to 4 | Launch: How does a camera send a picture to Earth from space? Then the spacewalk photo and the video | none | none | 10 |
| 5 to 8 | The props and the points: The Scout props, the Ranger props, how a slot locks, and the points | [Scout pp. 25 to 26](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=26); [Ranger p. 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44) | 10 / 15 | 12 |
| 9 | Score the runs: , PAUSE HERE, worksheet Part 1 | [Scout pp. 25 to 26](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=26); [Ranger p. 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44) | 10 / 15 | 8 |
| 10 and 11 | It has to stay, and the link | [Ranger p. 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44) | 0 / 5 (the link) | 8 |
| 12 | Fit and slack: , PAUSE HERE, Parts 2 and 3 | not in the manual (made-up sizes) | none | 8 |
| 13 and 14 | Plan and exit: and Part 4 | none | none | 4 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Part 1.**

1. Run A: 10.
2. Run B: 0. The vehicle is still holding it.
3. Run C: 10.
4. Run D: 15.
5. Run E: 10. The link points are lost.
6. Run F: 15. The points come back when it is installed again.
7. Open. Thruster guards, cables, a hook or claw that has not fully let go, or a tether that catches the SGANT.

**Part 2.**

8. 3 - 2.1 = 0.9 cm.
9. 0.45 cm each side, 4.5 mm.
10. Yes, 20 - 3 = 17 cm longer.

**Part 3.**

11. 100 - 70 = 30 cm.
12. No. 1.2 m is 20 cm more than the 1 m cable.
13. Open. The cable could pull the link out. Examples of changes: route the cable away from the guards, hold the cable with the arm while backing, or back away slowly in a straight line.
14. Open. Either order can be argued; accept any reason that uses the cable length, the port position or the vehicle's view.

**Part 4.** Open. Check that the plan says what holds the SGANT and how it is lined up with the slot.

**Graphic organizer** (in the order of the blanks)

- Part 1. Props and points: 2 gallon, 5 gallon, 2, 1, corrugated, slot, 1 1/4, 10, 10, 5, 15, ROV, below, whole run
- Part 2. How a slot locks it: slot, through, up
- Part 3. Fit and slack: 0.9, 30

</details>

## Going further

- Make a slot in a piece of cardboard and a section of dowel. Find out how far the dowel can be off line and still go through.
- Measure how much play your vehicle's way of holding the SGANT has (a claw, a hook, something else). Is it more than 4.5 mm?
- Draw the path your vehicle takes to back away without touching the cable.

Sources: [2027 SCOUT Manual, Task 2.4, pp. 25 to 26](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=26); [2027 RANGER Manual, Task 2.5, p. 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=43). Paraphrased.
