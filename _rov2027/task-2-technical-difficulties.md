---
code: "2.6"
label: "Task 2.6 (Ranger): Technical Difficulties"
subtask: "Task 2.6 (Ranger): Technical Difficulties"
title: "Technical Difficulties: Surfacing After Losing Communications"
order: 6
task: 2
classes: [ranger]
slides: /rov2027/technical-difficulties-slides/
slides_label: "Slides"
subtitle: "Ranger: cut the vehicle's communications and have it surface by itself, by program or by buoyancy, then signal. Points, ideas for noticing the loss (one worked as an example), buoyancy arithmetic and a plan. Two printable pages."
source: original
extra_links:
  - { label: "Worksheet: score the runs, one idea for noticing, buoyancy (2 pages)", url: /rov2027/technical-difficulties-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written by Claude 2026-12-14. Task facts are from my reading of the 2027 RANGER Manual, Task 2.6, printed pp. 43 to 45 (the points list is on p. 33). Paraphrased. Ranger only; Scout has no such task. The background in the slides (real ROV protocols) is a paraphrase of the 2027 SCOUT Manual's background, which the Zero-G seminar also uses (p. 14); I did not re-check that page. I did not run tools/check_content.py.
- Not from the manual and made up: the watchdog timing (a message every 0.5 s, a 2 s wait), the vehicle's mass and volume, its rise speed (0.1 m/s) and the thrust speed (0.5 m/s), and the pool depth. The idea of a watchdog is a common one, not something the manual names.
- Task 2.6 is worth 30 of the Ranger Task 2 total of 155 (2.1 is 45, 2.2 is 25, 2.3 is 20, 2.4 is 20, 2.5 is 15, 2.6 is 30); the items add up to the manual's total.
- No photo and no video. I searched for a video about an ROV that loses its tether and found only forum and documentation pages. The drawings (three surfacing methods, the watchdog) are ours.
- The slides have no PAUSE bars, because you said you wanted to think about them.
- Standards are not on this page and none were checked. Nothing here has been tried with students, and no step was run.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

On a real mission an ROV can lose its connection to the surface, and nobody can fix it with a joystick. So operators decide ahead of time what the vehicle does alone. Task 2.6 is that decision made into a task: the team cuts the vehicle's communications and the vehicle has to get itself to the surface and tell the station.

**Materials:** a calculator.

<figure>
  <img src="{{ '/assets/img/rov2027/surfacing-tiers.svg' | relative_url }}" alt="Three columns: fully autonomous 20 points, initiate a program 10 points, buoyancy 5 points" style="max-width: 100%; height: auto;">
  <figcaption>The three ways to surface. Our drawing; the points are from the manual.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/watchdog-timeline.svg' | relative_url }}" alt="Messages arrive every half second then stop; after two seconds of silence the vehicle assumes communications are lost" style="max-width: 100%; height: auto;">
  <figcaption>One idea for noticing, a watchdog timer. Our drawing, with made-up numbers.</figcaption>
</figure>

## The task in the manual

The team cuts the vehicle's communications, but not its power, while it sits on the bottom in the 1 meter blue square (the same square as Task 2.2). It must then surface with the team hands free: fully autonomous (20 points; no program may be started before communications are cut), a program started before the cut that acts a set time after (10 points), or natural buoyancy (5 points). A document describing the protocol is worth 5 points, and a signal to the station after surfacing (a message or lights that start only after the loss) is worth 5. ([2027 RANGER Manual, Task 2.6, pp. 43 to 45](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44).)

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet and do both pages.
3. Open the answer key below to check your work.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes.

## Learning goals

Students can:

1. Say what each part of Task 2.6 is worth and the most a team can score.
2. Tell the three surfacing methods apart and score a run.
3. Compare ways a vehicle could tell that communications are lost, and the trade-off in how long to wait if it watches for silence.
4. Work out the net lift of a vehicle and how long it takes to rise.
5. Choose which surfacing method to build first and say why.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 to 3 | Launch: A game controller loses its connection: what should the game do? Then how real ROVs plan for failure | none | none | 10 |
| 4 to 7 | The task and the points: to 10 | [Ranger pp. 43 to 45](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44) | 0 / 30 | 12 |
| 8 | Noticing the loss: Four ideas for how a vehicle could know it is alone, one drawn out | not in the manual | none | 10 |
|  | Score the runs: Worksheet Part 1 | [Ranger pp. 43 to 45](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44) | 0 / 30 | 8 |
| 11 | Buoyancy: and worksheet Parts 3 and 4 | not in the manual (physics) | none | 8 |
| 12 and 13 | Plan and exit: and Part 5 | none | none | 4 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Part 1.**

1. Run A: 30 (5 + 20 + 5).
2. Run B: 20 (5 + 10 + 5).
3. Run C: 15 (5 + 5 + 5).
4. Run D: 25. The signal does not count, because the lights were on before communications were lost.
5. Run E: 10. A program started before communications were cut is the initiate-a-program method, however the team describes it.
6. Re-engage communications, reposition in the blue square, and start again.
7. 30.

**Part 2.**

8. Task 2.2, Orbital Fumble Recovery (the lesson before this one).

**Part 3.**

9. 4 messages.
10. 12.0 s.
11. 11.0 s.
12. One late message looks like silence, so the vehicle thrusts up while the pilot is driving.

**Part 4.**

13. 0.3 kg; 0.3 x 9.8 = about 2.9 N.
14. 3 / 0.1 = 30 s.
15. 15 s + 3 / 0.5 = 15 + 6 = 21 s. The program is faster than buoyancy.

**Part 5.** Open. Check that the plan names a surfacing method, how the vehicle signals (starting after the loss), and a test.

</details>

## Going further

- Compare two or three ways a program could notice the loss, and say how each could give a false alarm.
- Float a weighted bottle in a tank and measure how fast it rises. Is it more or less than 0.1 m/s?
- Look at the Zero-G seminar's reading on lost communications and say which of its ideas this task tests.

Sources: [2027 RANGER Manual, Task 2.6, pp. 43 to 45](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=44). Paraphrased.
