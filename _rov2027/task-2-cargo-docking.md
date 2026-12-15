---
code: "2.3 / 2.4"
label: "Task 2.3 (Scout) and 2.4 (Ranger): Cargo Docking"
subtask: "Task 2.3 (Scout) and 2.4 (Ranger): Cargo Docking"
title: "Cargo Docking: Catch the Pass"
order: 4
task: 2
classes: [scout, ranger]
slides: /rov2027/cargo-docking-slides/
slides_label: "Slides"
subtitle: "Carry a cargo payload into a docking bay. Scout gets 10 points. Ranger gets 10 by hand or 20 hands-off, guided by a camera in the bay and a printed tag. Scoring, camera rules, and ideas for how a program could use the tag. Two printable pages."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/cargo-docking-organizer/ }
  - { label: "Worksheet: scores, camera rules, ideas for using the tag (2 pages)", url: /rov2027/cargo-docking-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Written by Claude 2026-12-14. Task facts are from my reading of the 2027 SCOUT Manual (Task 2.3, printed p. 25) and the 2027 RANGER Manual (Task 2.4, printed pp. 41 to 43). Paraphrased. I did not run tools/check_content.py.
- The Ranger text calls the payload's pipe 2 inch in one place and 1 inch in another. I don't know which; check the manual or MATE.
- I did not read what the Scout manual says if the payload comes out of the port. The sheet does not ask.
- Run E on the worksheet (a pilot touches the controls during an autonomous attempt, then flies it in by hand) is scored 10 in the key. That is my reading of the manual (a hand insertion is 10); please check it with MATE or the regional rules.
- Not from the manual and made up: the picture width (640 pixels), the tag width (40 pixels at 1 m) and the steering formula. They are there to practice a couple of ideas for a program; they are two ideas among several, not the answer, and the sheet and slides say so. The tag in the drawing is a stand-in, not MATE's AprilTag.
- Photo: NASA Johnson Space Center, public domain (Wikimedia Commons; licence read today). One YouTube video (VideoFromSpace, 'Robotic arm catch! Space station astronauts pick up a Cygnus spacecraft'). I did not watch it; I only checked that it embeds, and the slide bullets come from its title. Please watch it before class. I did not find a good video about AprilTags.
- The drawings (Scout props, Ranger props, camera view) are ours, from the manual's words, not to scale.
- Standards are not on this page and none were checked. Nothing here has been tried with students, and no step was run.
- Redrawn 2026-12-14 from the 2027 RANGER Manual text only (no 2026 recipe exists for this prop): the Ranger payload is a bucket with a flat corrugated piece, a U-bolt, and a pipe with a tag on its end; the bay is shown as a cutaway with the camera at least 15 cm down the pipe. Shapes and sizes are my guesses.
- Scout payload and port redrawn 2026-12-14: a 3 inch capped pipe with a 1/2 inch stem and a rope; a 2 inch port with a wide reducer collar. The Scout text only says 3 inch and 1/2 inch PVC, a rope, and a 2 inch port with a 3 to 2 inch reducer bushing; how the payload actually goes in (which part, and how far) is my guess.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only slides, rows and sections are tagged R; the Materials list was moved to the top or dropped (nothing but pencils). Sessions are 2 to 4 hours, not 45 minutes, so the minutes are the old plan's and are likely short for an engaged class. The manual references and points in the table were added from the manuals' printed pages and have not been checked line by line.
-->

In space, the supply ship does not dock itself. A robot arm catches it and brings it in. Task 2.3 for Scout and 2.4 for Ranger is the pool version: carry a cargo payload to a docking bay and put it in. Ranger gets a camera in the bay, because the payload hides the vehicle's own view, and can earn double for letting the program do it.

**Materials:** a calculator.

<figure>
  <img src="{{ '/assets/img/rov2027/cygnus-canadarm2-nasa.jpg' | relative_url }}" alt="A cargo spacecraft with orange solar panels held at the end of a robot arm against black space" style="max-width: 100%; height: auto;">
  <figcaption>A Cygnus cargo spacecraft in the grip of the Canadarm2 arm. NASA Johnson Space Center, public domain, <a href="https://commons.wikimedia.org/wiki/File:The_Cygnus_XL_cargo_spacecraft_is_pictured_in_the_grips_of_the_Canadarm2_robotic_arm_(iss074e0458279).jpg">via Wikimedia Commons</a>.</figcaption>
</figure>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/yGB5lNmKfeM?rel=0" title="Robotic arm catch! Space station astronauts pick up a Cygnus spacecraft" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>Astronauts catching a Cygnus spacecraft with the robot arm, from VideoFromSpace, embedded from YouTube. If it does not load, skip it.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-cargo-scout.svg' | relative_url }}" alt="A cargo payload on a rope and a docking port with a wide reducer on top" style="max-width: 100%; height: auto;">
  <figcaption>The Scout props. Our drawing from the manual's words; shapes and sizes are guesses.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/prop-cargo-ranger.svg' | relative_url }}" alt="A bucket payload with a U-bolt and a pipe with a tag, and a docking bay: a pipe with a camera looking up" style="max-width: 100%; height: auto;">
  <figcaption>The Ranger props. Our drawing from the manual's words; shapes and sizes are guesses.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/rov2027/cargo-camera-view.svg' | relative_url }}" alt="Three camera views: a small tag off to the right, a bigger tag near the center, and a tag filling the pipe" style="max-width: 100%; height: auto;">
  <figcaption>What the bay camera might see as the payload comes in. Our drawing; the tag is a stand-in, not MATE's.</figcaption>
</figure>

## The task in the manual

Scout: carry the cargo payload (3 inch and 1/2 inch PVC, with a rope) into a docking port (2 inch PVC with a reducer on top). The payload must be off the vehicle and in the port: 10 points. It weighs under 10 N in water. ([2027 SCOUT Manual, Task 2.3, p. 25](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=25).)

<details class="ranger-box" markdown="1" open>
<summary><span class="rbadge">R</span> Ranger only: the bucket, the camera and the tag</summary>

Ranger: carry a 5 gallon bucket payload by its U-bolt only into a 4 inch pipe on a base with a camera inside looking up. The pipe at the bottom of the payload has a printed tag on its end. The monitor on the surface shows the camera, or a team may bring its own camera and bay under size rules. Put it in by hand for 10 points, or start the program on the surface and take your hands off for 20. If the payload comes out, the points are lost until it goes back in. ([2027 RANGER Manual, Task 2.4, pp. 41 to 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=42).)

</details>

## If you were not in class

You can do this lesson on your own.

1. Click through the slides. Press N to see the speaker notes.
2. Print the worksheet. Scouts do Part 1 (runs A and B) and Part 4. Ranger students do all of it.
3. Open the answer key below to check your work.
4. Tell your teacher one thing that surprised you.

You need a pencil and a calculator. Allow about 30 minutes.

## Learning goals

Students can:

1. Say what each class earns in this task and what happens to the points if the payload comes out.
2. Work out the size limits for a company-built bay.
3. Try out ideas for using a tag's position and size in a picture, and come up with others.
4. Say what the program should do when it loses the tag.
5. Choose how to carry the payload and what to practice first.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| 1 to 4 | Launch: How do you park a car in a tight spot? Then the real cargo ship and the video | none | none | 10 |
| 5 to 7 | The props and the points: The Scout props, the Ranger props and the points | [Scout p. 25](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=26); [Ranger pp. 41 to 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=42) | 10 / 10 or 20 | 10 |
| 8 | Score the runs: , PAUSE HERE, worksheet Part 1 | [Scout p. 25](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=26); [Ranger pp. 41 to 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=42) | 10 / 10 or 20 | 8 |
| <span class="rbadge">R</span> 9 to 11 | The bay camera: What the camera sees, bringing your own, and hands-off rules | [Ranger pp. 41 to 42](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=42) | none | 10 |
| <span class="rbadge">R</span> 12 | Ideas for using the tag: , PAUSE HERE, Parts 2 and 3 (Ranger) | not in the manual (made-up numbers) | none | 8 |
| 13 and 14 | Plan and exit: and Part 4 | none | none | 4 |

## Answer key

<details markdown="1">
<summary>Show the answer key (check your own work first)</summary>

**Part 1.**

1. Run A: 10.
2. Run B: 0.
3. Run C: 10.
4. Run D: 20.
5. Run E: 10 (my reading: a hand insertion is worth 10; check the rules).
6. Run F: 0. The payload came out, so the points for it are lost, and it was never put back.
7. Open. The program has to find the bay and line up with no help from a person. That is much harder than flying it in.

**Part 2.**

8. 50 cm (25 cm each way from the center).
9. 40 cm (55 - 15).
10. Open. If the pipe were clear, the camera could see the vehicle and its surroundings, and the team could use more than the view through the port.

**Part 3.**

11. Right, 80 / 320 = 0.25.
12. Left, -70 / 320 = about -0.22.
13. Nothing; go straight ahead.
14. The tag is twice as wide as at 1 m, so 0.5 m away.
15. The tag is half as wide as at 1 m, so 2 m away.
16. Open. Example: if the tag is off to one side, steer toward the middle; if it is centered but small, move closer; if centered and big, go slowly in.
17. Open. Examples: stop, back up, or turn slowly to look for it. Accept any plan that does not blindly push forward.

**Part 4.** Open. Check that the plan carries the payload by the U-bolt (Ranger) or rope (Scout) and says how the port will be seen.

**Graphic organizer** (in the order of the blanks)

- Part 1. Props and points: rope, bucket, U-bolt, tag, reducer, camera, 10, 10, 10, 20, regain
- Part 2. The bay camera (Ranger): far, close, view
- Part 3. Rules (Ranger): 4, 15, 60, 50, opaque, surface, surface
- Part 4. Steering by the tag (Ranger): 320, right, 0.5

</details>

## Going further

- Print a square pattern, hold it in front of a camera at 1 m and 0.5 m, and measure its width in pixels. Does the width go as 1 divided by the distance?
- Compare two or three ways a program could use the tag, and say what each does when the tag is lost.
- The manual says additional corrugated plastic may be added to the payload to hide the vehicle's view. How would you change your plan if the cameras on the vehicle were blocked?

Sources: [2027 SCOUT Manual, Task 2.3, p. 25](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=25); [2027 RANGER Manual, Task 2.4, pp. 41 to 43](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=42). Paraphrased.
