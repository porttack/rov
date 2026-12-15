---
code: "2.1"
label: "Task 2.1: Solar Panel Pit Stop"
subtask: "Task 2.1: Solar Panel Pit Stop"
title: "Solar Panel Pit Stop: Swap the Panel, Switch the Power"
order: 1
task: 2
classes: [scout, ranger]
slides: /rov2027/solar-panel-slides/
slides_label: "Slides"
subtitle: "Scout swaps a solar panel for 20 points. Ranger does seven steps in order, switching the power off first, for 45. Order, scoring and what a bump costs, then fitting and lifting arithmetic. Two printable pages."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/solar-panel-organizer/ }
  - { label: "Worksheet: order, scores, fitting and lifting (2 pages)", url: /rov2027/solar-panel-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written by Claude 2026-12-14. Task facts are from my reading of the 2027 SCOUT Manual (Task 2.1, printed pp. 23 to 24) and the 2027 RANGER Manual (Task 2.1, printed pp. 34 to 36; the points and the LED rule on p. 36). Paraphrased; no quote is over 25 words. I did not run tools/check_content.py.
- The manual says both the breaker and the main power must be disconnected before the panel comes out, and both reconnected after, but it does not say which of each pair comes first. The sheet accepts either order for steps 2 and 3 and for steps 6 and 7.
- Not from the manual: the outside sizes of PVC (about 6 cm for 2 inch, about 2.1 cm for 1/2 inch), and 1 kg = 9.8 N. The sheet says so on its face. Check real pipe.
- The drawings (panel and frame, the seven steps, the breaker and plug) are ours. Which way the handle starts, and every shape and size, are guesses.
- Added 2026-12-14: a NASA photo (an astronaut on Canadarm2 during a spacewalk to install new roll-out solar arrays; public domain; licence read from Wikimedia Commons) and a YouTube video (VideoFromSpace, a roll-out array installation; not watched by me, only checked that it embeds; the slide bullets come from its title). Both show installing NEW arrays, not repairing a damaged one; I found no photo or video of a damaged array being swapped. I did not find a breaker or plug video; a CC BY-SA photo of a real circuit breaker exists on Commons but I did not use it. The deck went from 14 to 16 slides, so the slide numbers in The period changed.
- Standards are not on this page and none were checked. Nothing here has been tried with students, and no step was run.
- Redrawn 2026-12-14 from the 2027 RANGER Manual text only (no 2026 recipe exists for this prop): a new Ranger-only drawing (panel with the black damage tape, breaker, plug and socket) was added to the lesson page; the Scout panel and frame drawing is unchanged. Shapes and sizes are my guesses.
- Scout panel and frame redrawn 2026-12-14: the panel is a corrugated sheet with a 2 inch pipe across the top and a U-bolt; a new end-on picture shows the wide 2 inch pipe resting on two frame pipes 3.5 cm apart with the sheet between them. From the Scout manual's words only (no 2026 recipe); the sheet size and the frame shape are my guesses.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

In a pit stop, everything is fast, and the order matters. Task 2.1 is a pit stop for a spacecraft's solar panel. A damaged panel comes out and a new one goes in. For Scout that is two jobs. For Ranger the power must be switched off first and on again afterward, so it is seven jobs that go in a set order.

**Materials:** a calculator.

<figure>
  <img src="{{ '/assets/img/rov2027/solar-array-spacewalk-nasa.jpg' | relative_url }}" alt="An astronaut in a white spacesuit on the end of a robot arm, next to a white box of equipment, against black space" style="max-width: 100%; height: auto;">
  <figcaption>An astronaut on the end of the Canadarm2 robot arm during a spacewalk to install new roll-out solar arrays, Expedition 65. NASA, public domain, <a href="https://commons.wikimedia.org/wiki/File:ISS-65_Thomas_Pesquet_during_a_solar_array_installation_spacewalk.jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/5Hvmv1VFRkE?rel=0" title="Spacewalkers Install Final ISS Roll-Out Solar Array for Power Boost!" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>Astronauts installing a roll-out solar array on the space station, from VideoFromSpace, embedded from YouTube. If it does not load, skip it.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-solar-panel.svg' | relative_url }}" alt="A solar panel with a 2 inch pipe and a U-bolt on top, and a frame of two parallel pipes it fits between" style="max-width: 100%; height: auto;">
  <figcaption>The panel and its frame. Our drawing from the manual's description; shapes and sizes are guesses.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-solar-ranger.svg' | relative_url }}" alt="The Ranger solar panel pit stop props: a panel with a strip of black tape, a U-bolt and a frame; a breaker with a handle and blue light; a power plug in a socket with a green light" style="max-width: 100%; height: auto;">
  <figcaption>The Ranger props: the panel with its damage tape, the breaker and the power plug. Our drawing from the manual's words; shapes and sizes are guesses.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/solar-pit-stop-order.svg' | relative_url }}" alt="Seven numbered boxes: find the damage, turn the breaker handle, pull the power plug, remove old panel, install new panel, plug power back in, turn the handle back" style="max-width: 100%; height: auto;">
  <figcaption>The Ranger steps in order. Our drawing; the steps and points are from the manual.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/solar-breaker-plug.svg' | relative_url }}" alt="A breaker handle up with a blue light on and turned with the light off, and a plug in a socket with a green light on and out with the light off" style="max-width: 100%; height: auto;">
  <figcaption>The breaker and the power plug, Ranger only. Our sketch; shapes and sizes are guesses.</figcaption>
</figure>

## The task in the manual

Scout removes the damaged panel and carries it to the pool deck (10 points), then installs the new panel between two parallel pipes with its 2 inch pipe touching both (10 points). ([2027 SCOUT Manual, Task 2.1, pp. 23 to 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=24).)

<details class="ranger-box" markdown="1" open>
<summary><span class="rbadge">R</span> Ranger only: the seven steps</summary>

Ranger does these in order: find the damaged area, shown to the judge as black tape on a video screen (5); turn the breaker handle 90 degrees so a blue light goes out (5); pull the power plug so a green light goes out (5); remove the damaged panel (5); install the new panel (15); plug the power back in (5); turn the handle back so the blue light comes on (5). Both lights must stay on for the rest of the run, or the points for turning one on are lost until it is turned back on. A team may stop part way, do other tasks and return, as long as the order holds. ([2027 RANGER Manual, Task 2.1, pp. 34 to 36](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=35).)

</details>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet. Scouts do parts 1a, 1b and 3. Ranger students do all of it.
3. Open the answer key below to check your work.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes.

## Learning goals

Students can:

1. Say what each class does in Task 2.1 and what each step is worth.
2. Put the Ranger steps in an order that follows the manual, and say why the power goes off first.
3. Work out a score when a light is bumped off and turned back on.
4. Say why the panel stops in its frame, and turn a force in newtons into kilograms.
5. Choose which step to practice first and say why.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 to 5 | Launch: Why do you switch the power off before you fix something? Then the panel and its frame | none | none | 10 |
| 6 to 9 | The jobs and the points: Scout's two jobs, the Ranger order, the breaker and the plug, and the points table | [Scout pp. 23 to 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=24); [Ranger pp. 34 to 36](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=35) | 20 / 45 | 12 |
| 10 | Order and scores: , PAUSE HERE, worksheet Part 1 | [Scout pp. 23 to 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=24); [Ranger pp. 34 to 36](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=35) | 20 / 45 | 8 |
| <span class="rbadge">R</span> 11 and 12 | The lights must stay on: , PAUSE HERE, Part 2 (Ranger) | [Ranger p. 36](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=37) | 0 / 10 | 8 |
| 13 and 14 | Carrying and fitting: , PAUSE HERE, Part 3 | not in the manual (sizes and forces) | none | 8 |
| 15 and 16 | Plan and exit: and Part 4 | none | none | 5 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Part 1a.** 10 and 10, total 20. Installed means no longer touching the ROV and between the two parallel pipes (with the panel's 2 inch pipe touching both).

**Part 1b.** Order and points:

| Step | Order | Points |
|---|---|---|
| Find the damaged area | 1 | 5 |
| Turn the breaker handle 90 degrees | 2 or 3 | 5 |
| Pull the power plug | 3 or 2 | 5 |
| Remove the damaged panel | 4 | 5 |
| Install the new panel | 5 | 15 |
| Plug the power back in | 6 or 7 | 5 |
| Turn the handle back | 7 or 6 | 5 |
| **Total** | | **45** |

**Part 2.**

3. 40. The bump costs the 5 points for turning the blue light on.
4. 45. Turning the light back on earns them again.
5. 35 (5 + 5 + 5 + 5 + 15).

**Part 3.**

6. Yes.
7. No. The 2 inch pipe is about 6 cm across and the gap is about 3.5 cm, so it rests on top of the frame pipes, touching both. That is what the manual calls installed.
8. About 2.5 cm.
9. About 1 kg (10 / 9.8 = 1.02).
10. Yes. 15 N is left over at least, since a panel weighs less than 10 N.
11. Open. The U-bolt is built to be a handle, so it will not bend, and the sheet could crease or slip off a tool.

**Part 4.** Open. Check that the order is legal (the power off before the panel comes out, the new panel in before the power goes back on) and that the tool named could really hold a U-bolt.

**Graphic organizer** (in the order of the blanks)

- Part 1. Why power off first: off, shocked
- Part 2. The panel and the frame: U-bolt, 2 inch, 10, 1/2 inch, 3.5, 10, 10, 20, ROV, both
- Part 3. Ranger: seven steps in order: tape, 5, 90, out, 5, out, 5, deck, 5, 15, on, 5, on, 5, 45
- Part 4. The lights must stay on: on, 5, earn
- Part 5. Carrying and fitting: U-bolt, 1, 6, 3.5, rests on top

</details>

## Going further

- Cut a strip of cardboard to model the panel and two dowels 3.5 cm apart to model the frame. Try to install the panel with two or three different ways of holding the U-bolt (a hook, a claw, a loop of rope, something else) and compare them.
- Time each of the seven steps in a pool. Which two are the slowest? Is the install worth three times a normal step in time?

Sources: [2027 SCOUT Manual, Task 2.1, pp. 23 to 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=24); [2027 RANGER Manual, Task 2.1, pp. 34 to 36](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=35). Paraphrased.
