---
code: "2.2 / 2.3"
label: "Task 2.2 (Scout) and 2.3 (Ranger): Video Review"
subtask: "Task 2.2 (Scout) and 2.3 (Ranger): Video Review"
title: "Find the Eye: From x and y to Latitude and Longitude"
order: 3
task: 2
classes: [scout, ranger]
slides: /rov2027/find-the-eye-slides/
slides_label: "Slides"
subtitle: "Read a hurricane's position off a map in degrees and minutes, starting from the coordinate plane. Two printable worksheets. Ranger adds a day with the Hurricane Map Tool."
source: original
extra_links:
  - { label: "Graphic organizer: fill in as we go (2 pages)", url: /rov2027/find-the-eye-organizer/ }
  - { label: "Worksheet: x and y, then latitude and longitude (2 pages)", url: /rov2027/find-the-eye-worksheet/ }
  - { label: "Worksheet: the curved map (1 page)", url: /rov2027/find-the-eye-curved-worksheet/ }
---

<!-- DRAFT NOTES (delete before publishing)
- Moved here from the porttack.com draft post (2026-12-11). Date and publish status are yours.
- Scout source: 2027 SCOUT Manual, Task 2.2 "Video Review: AI Predictions From Satellite Imagery," printed pp. 23 to 24 (the eye reading is on p. 24). Ranger source: 2027 RANGER Manual, Task 2.3, printed pp. 37 to 41. I read both from the PDFs in attic/ and checked the printed page from the footer, but did not run the check_content tool on this page.
- The hurricane, the ship and the numbers on the worksheets are made up. Hilo (19 degrees 43 minutes N, 155 degrees 05 minutes W) is real, rounded from memory. Check it before you print.
- The worksheets stop at minutes. The competition also wants seconds.
- I do not know whether the competition map is straight-gridded or curved. The manual only says it has longitude and latitude lines.
- Step 3 (the AI graphic) is not covered by a worksheet. See the last section. The district filter blocks AI tools, so the plan there is open.
- No standards alignment yet; this lesson is not in a carrier file.
- Slides added 2026-12-13 (rov2027/find-the-eye-slides.html), built on the Why We Float deck. The speaker notes are Claude's wording. Hilo is quoted from memory in the notes; check it. Only the slide pages were viewed in headless Chrome, not the whole deck.
- Not viewed in a browser. I only rendered the worksheets to PDF to check that each page fits on one sheet.
- Hurricane Map Tool (rov2027/maptool.html) linked from Materials 2026-12-13; that link is an addition.
- Ranger day added 2026-12-13 (the Ranger section, two answer-key paragraphs, and the eye-check embed). All of it is Claude's wording. Check: the sample sheet numbers are from RANGER p. 38 (I read the PDF); the answer key arithmetic was done by hand and from the tool's own category function, not rechecked against NOAA. The 50-minute timing is a guess. A printed data sheet and a hand-plotting grid for step 1 do not exist yet. The slide numbers (12 to 17 and "slide 14") must match the deck; recheck if slides move (slides 18 to 23 are Ranger).
- The Hurricane Map Tool frames are live copies of the tool (rov2027/maptool.html, ?embed=). They print as the address. Not viewed in a browser.
- Hurricane Path Practice (rov2027/hurricane-practice.html, assets/js/rov2027/, tools/check_hurricane_practice.mjs) added 2026-12-13, built like the unplugged generators. All storms and numbers are made up. The three storm names and the spin directions are general knowledge, not checked against a source in this repo. The Saffir-Simpson ranges are the Ranger manual's (p. 39), used in every region because the competition uses them; other regions' agencies use other scales.
- Added 2026-12-14: two hurricane-eye satellite pictures (NOAA, public domain; licences read from Wikimedia Commons that day) and a YouTube video (not watched by me, only checked that it can be embedded; the channel looks like a re-upload of NASA footage, which I did not confirm). The deck gained two slides (4 and 5), so every later slide number moved up by two. The old text said sixteen slides; the deck already had 23 before this.
- Added 2026-12-28 (Claude's wording): the real-storm timelapses (Materials, one Plan row, Going further, Test your rules, slides 18 and 26; the 30 and 15 minutes are guesses) and slide numbers reset to the 26-slide deck. The 10 minutes is a guess. The pictures are NOAA GOES, the tracks NHC HURDAT2.
- Reworked 2026-12-14 at the teacher's request: a Plan table (manual references with links, points for Scout and Ranger, minutes) replaced The period; Ranger-only rows are tagged R. The manual references and points were added from the manuals' printed pages and have not been checked line by line. Minutes are the old plan's.
- Open questions from the teacher, 2026-12-15. The manual does not say how the competition map is divided (whole degrees, ticks, or minutes), whether a ruler or other tool may be used to read between the lines, or whether the 5 arcminutes is a box (each of latitude and longitude within 5 arcminutes) or a distance; the text says both values must be within 5 arcminutes of the proper location, so I treat it as a box. The practice examples are on the Competition Class page (not seen by me). The tick marks on our worksheet maps are made up. The eye is worth 10 points for Scout and 5 for Ranger.
- Restructured 2026-12-15 at the teacher's request: the eye is the Scout and Ranger task, with the points for each class stated, and the Ranger steps are in an R box. The three practice-map styles are our guesses; the manual does not describe the map's marks, and I could not open MATE's practice examples (the Competition Class page lists them without a link in the text I could read).
-->

Task 2 has a job that has nothing to do with the robot. The team gets a map of the Pacific with a hurricane on it and has one try to say where the eye is, in latitude and longitude, within 5 arcminutes. The points are all or nothing, so before we build anything, we spend a period on how to read a map.

The trick is that kids already know most of it. It is the coordinate plane from math class, with different names on the axes.

<div class="fig-row">
<figure>
  <img src="{{ '/assets/img/rov2027/hurricane-isabel-eye.jpg' | relative_url }}" alt="Two satellite views of Hurricane Isabel in grey tones: the whole storm, and a close-up of the eye at its center" style="max-width: 100%; height: auto;">
  <figcaption>Hurricane Isabel, 2003, from a weather satellite: the whole storm and the eye up close. NOAA, public domain, <a href="https://commons.wikimedia.org/wiki/File:Hurricane_Isabel%27s_Eye,_2003_(50700828937).png">via Wikimedia Commons</a>.</figcaption>
</figure>
<figure>
  <img src="{{ '/assets/img/rov2027/hurricane-harvey-eye.jpg' | relative_url }}" alt="A satellite close-up of the dark eye of Hurricane Harvey, with ragged clouds around it" style="max-width: 100%; height: auto;">
  <figcaption>The eye of Hurricane Harvey (Category 4) from the GOES-16 satellite. NOAA, public domain, <a href="https://commons.wikimedia.org/wiki/File:GOES-16_Satellite_image_of_the_eye_of_Category_4_Hurricane_Harvey.png">via Wikimedia Commons</a>.</figcaption>
</figure>
</div>

<figure class="video-fig">
  <iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/ZP2Nj9gcWq8?rel=0" title="Hurricane Florence's well-defined eye seen from space" frameborder="0" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" style="max-width: 100%;"></iframe>
  <figcaption>A hurricane eye from the space station, on YouTube (channel: VideoFromSpace; it looks like re-uploaded station footage, which I did not confirm). If it does not load, skip it.</figcaption>
</figure>

## The task in the manual

**The eye (both classes).** At the start of the run the team gets a map with longitude and latitude lines and a hurricane with a clear eye. They report **both** values to the station judge in degrees, minutes and seconds, and each must be within 5 arcminutes of the true position. They get one try. The manual's own example is 18°28'N, 153°11'W. ([2027 SCOUT Manual, Task 2.2, p. 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=25); [2027 RANGER Manual, Task 2.3, p. 37](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=38).)

**Points.** Scout: the eye reading is worth 10 of Task 2's 50 points, and that is all of Scout's hurricane task. Ranger: the eye reading is worth 5 of Task 2's 155 points.

<details class="ranger-box" markdown="1" open>
<summary><span class="rbadge">R</span> Ranger only: the data sheet, the track and the AI graphic</summary>

**Ranger** adds two more steps ([2027 RANGER Manual, Task 2.3, pp. 38 to 41](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=39)), up to 15 more points:

1. The team then gets a data sheet of 8 latitude and longitude points, in degrees and minutes, with wind speed, pressure and sea surface temperature. They plot all 8 in mapping software and show the judge (5 points).
2. They make a track image with each point's wind speed and a Saffir-Simpson key (5 points).
3. They write an AI prompt from the data and show the judge a graphic of the hurricane's predicted path, with at least four estimated points past the last one (5 points).

Ranger classes add a day for plotting and predicting, described in [Ranger: plotting and predicting](#ranger-plotting-and-predicting) below.

</details>

The skill underneath the eye reading is the same in both classes, so the two worksheets below serve both.

## What the map might look like

The manual says only that the map has longitude and latitude lines. It does not say how they are spaced, whether there are marks for minutes, or whether a ruler may be used. MATE's practice examples (listed under Product Demonstration Resources on the Competition Class page) are the place to see the real thing; I could not open them. These three maps are our guesses at what it could look like, all with the manual's own example, 18°28'N, 153°11'W.

<div class="fig-row">
<figure>
  <img src="{{ '/assets/img/rov2027/eye-map-10.svg' | relative_url }}" alt="A map with lines each degree and marks every 10 minutes, with the eye of a hurricane" style="max-width: 100%; height: auto;">
  <figcaption>Marks every 10 minutes: read the nearest mark, then judge the last few minutes.</figcaption>
</figure>
<figure>
  <img src="{{ '/assets/img/rov2027/eye-map-30.svg' | relative_url }}" alt="A map with lines each degree and a mark only at the half degree, with the eye of a hurricane" style="max-width: 100%; height: auto;">
  <figcaption>A mark at the half degree only (30 minutes): estimate between the marks.</figcaption>
</figure>
<figure>
  <img src="{{ '/assets/img/rov2027/eye-map-none.svg' | relative_url }}" alt="A map with only whole-degree lines, with the eye of a hurricane" style="max-width: 100%; height: auto;">
  <figcaption>Degree lines only: estimate the minutes.</figcaption>
</figure>
</div>

On the third map the gap between two lines is one degree, which is 60 minutes. If the eye is a third of the way from the 18°N line to the 19°N line, it is about 20 minutes, so 18°20'N. Five minutes of error is allowed on each value, so a careful estimate is enough. [Hurricane Path Practice]({{ '/rov2027/hurricane-practice/' | relative_url }}) makes fresh sets in any of these three styles: pick "Read the eye" and choose the map style.

## Learning goals

Students can:

1. Read and plot points as (x, y), across first, then up.
2. Say which of latitude and longitude is x and which is y.
3. Read a position off a map in degrees and minutes, within 5 minutes.
4. Convert degrees and minutes to a decimal, and explain why west is negative.

## Materials

- [Graphic organizer]({{ '/rov2027/find-the-eye-organizer/' | relative_url }}). Two pages, for students to fill in as the slides go by.
- [The slides]({{ '/rov2027/find-the-eye-slides/' | relative_url }}). Twenty-seven slides (the core lesson, then the curved map and the Ranger day), with a PAUSE HERE bar and timer before each worksheet page and for the real storms. Add `?outline=1` to print the speaker notes.
- [Worksheet: x and y, then latitude and longitude]({{ '/rov2027/find-the-eye-worksheet/' | relative_url }}). Two pages, one sheet front and back. Page 1 is a 0 to 10 grid. Page 2 is a map from 16°N to 22°N and 150°W to 156°W with ticks every 10 minutes.
- [Worksheet: the curved map]({{ '/rov2027/find-the-eye-curved-worksheet/' | relative_url }}). One page, for a second day or early finishers. Same part of the Pacific, drawn the way a globe gets flattened.
- The [Hurricane Map Tool]({{ '/rov2027/maptool/' | relative_url }}). It opens on hourly satellite pictures of five real hurricanes, and students find the eye in them and have it checked. That is for everyone. Its data sheet, plotting, wind labels, Saffir-Simpson key and AI prompt are for the Ranger day.
- [Hurricane Path Practice]({{ '/rov2027/hurricane-practice/' | relative_url }}). A fresh practice sheet every time, for a place anywhere in the world: reading the eye, minutes to decimals, plotting the track, categories and a prediction. Add `?key=1` to the address for the answer key.
- Pencils and a ruler per student.
- A world map or globe for the five-minute launch.

## Plan

Slides and sections marked <span class="rbadge">R</span> are Ranger only; a Scout class skips them. Minutes are the plan's; an engaged class takes longer, and a session of two to four hours has room for all of it.

| Slides | What | In the manual | Points: Scout / Ranger | Minutes |
|---|---|---|---|---|
| slides 1 to 5 | Launch: Ask where the nearest airplane or ship is and how you would tell someone | none | none | 5 |
| slides 6 to 9, worksheet page 1 | Page 1: x and y | not in the manual | none | 15 |
| slides 10 to 13 | Bridge: Put the map on the board | not in the manual | none | 5 |
| slides 14 to 15, worksheet page 2 | Page 2: Work the Hilo question together, to the nearest degree | [Scout p. 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=25); [Ranger pp. 38 to 41](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=39) | 10 / 5 | 20 |
| slides 16, 17, 19 and 20 | Close: Show the manual's own example, 18°28'N, 153°11'W, and ask students to find it on their map | [Scout p. 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=25); [Ranger p. 38](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=39) | 10 / 5 | 5 |
| slide 18, the [Hurricane Map Tool]({{ '/rov2027/maptool/' \| relative_url }}) | Real storms: stop the timelapse on an hour, find the eye, type the position | practice for the eye reading | 10 / 5 | 10 |
| <span class="rbadge">R</span> 21 to 27 | Ranger day: the manual's data sheet, plotting, the track, the AI prompt, the Hurricane Map Tool | [Ranger pp. 38 to 41](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=39) | 0 / 10 more (display 5, track 5; AI graphic 5) | a class period |

## Answer key

**Worksheet, page 1**

1. Island (3, 8). Ship (8, 2). Eye (6, 5).
2. Day 4 lands on the eye, (6, 5).
3. 2 across, 1 up.
4. Day 5 (8, 6). Day 6 (10, 7).
5. No. The storm passes through (8, 6), which is directly above the ship at (8, 2), four units north. It is not in the path, though a student who says "close" is right too.
6. The ship. Its x is 8 and the island's is 3, and bigger x is farther east.

**Worksheet, page 2**

1. Longitude is x. Latitude is y.
2. Hilo is 20°N, 155°W. It is really 19°43'N, 155°05'W, so rounding up to 20 surprises some kids.
3. Ship: 20°30'N, 151°15'W.
4. Eye: 17°43'N, 152°22'W. Accept 17°38' to 17°48' and 152°17' to 152°27', the manual's 5-minute tolerance.
5. 17 + 43/60 = 17.72, and 152 + 22/60 = 152.37, so the point is x = -152.37, y = 17.72.
6. Partner check. No key.

**Ranger day, the manual's sample sheet (p. 38)**

1. Point 1 is 30°13'N, 76°35'W, which is 30.2167, -76.5833. Point 8 is 33°39'N, 74°54'W, which is 33.65, -74.9.
2. Categories from the wind speeds, using the manual's table (p. 39): 141 is Category 1; 160 and 163 are Category 2; 194 and 202 are Category 3; 170 is Category 2; 148 and 131 are Category 1.
3. Wind peaks at point 5 (6 PM, 202 km/h). Pressure is lowest one point earlier, at point 4 (948 mb). Both are the storm's strongest stretch.
4. It heads north and west for two steps (25' and 18' west), then turns and heads east on every step after that. Latitude gains peak at 55' and fall to 5' by the last step.
5. The straight-line guess uses the last step, 5' north and 40' east, so it runs almost due east: 33°44'N 74°14'W, 33°49'N 73°34'W, 33°54'N 72°54'W, 33°59'N 72°14'W. Whether the real storm keeps turning is the point of the argument.

**Curved-map sheet** (the map is the same ocean with a different grid; 153°W is the only straight longitude line)

1. Longitude lines get closer together going north.
2. Latitude lines curve up at the ends, like a smile.
3. Hilo 20°N, 155°W. Ship (really 25°10'N, 143°00'W) 25°N, 143°W.
4. Yes. 153°W is the straight line.
5. Eye is really 16°20'N, 147°40'W. Accept 15°50' to 16°50'N and 147°10' to 148°10'W. I widened the tolerance to 30 minutes because estimating between curved lines is much harder than reading ticks on a flat grid.
6. 5 nautical miles. 60 nautical miles in a degree. (One minute of latitude is one nautical mile.)
7. Open answer. Looking for the idea that a sphere can't be flattened without stretching or tearing something.

## Going further

- **Seconds.** The competition wants degrees, minutes and seconds. One minute is 60 seconds, same idea one level down. Hand students the manual's 18°28'N, 153°11'W and have them write it as a decimal.
- **Why west is negative.** Longitude counts from a line through Greenwich, England. Going west from it, the numbers get more negative. This is the same number line as the x-axis, rotated onto a globe.
- **Other oceans.** The same kind of storm is a hurricane in the Atlantic and the eastern Pacific, a typhoon in the Northwest Pacific and a cyclone in the Indian Ocean and near Australia. Pick another place on Hurricane Path Practice to try the Southern Hemisphere, where latitude is south and the winds spin clockwise.
- **Real storms.** The [Hurricane Map Tool]({{ '/rov2027/maptool/' | relative_url }}) plays almost five days of Melissa (2025), Milton (2024), Kiko (2025), Ian (2022) or Beryl (2024), one picture an hour. The colors are cloud top temperature. Students stop on an hour, zoom in if they want, and type the position of the eye. The answer is the middle of the eye as seen in that picture, which can differ by a few minutes from the official track. These pictures are not what the competition map looks like, as far as I know; they are for practice reading a position.
- **Practice.** The manual lists practice examples for the eye reading under Product Demonstration Resources, on the MATE Competition Class page. Students type their reading from one of those maps, and MATE's answer, into the eye check below. It says how many arcminutes off each value is and whether both are inside 5. (At the competition there is one try and no answer, so this is for practice only.)

{% include maptool-embed.html view="eye" title="The eye check in the Hurricane Map Tool" height="360" %}

## Ranger: plotting and predicting

This is a second day, for Ranger classes. Scouts stop at the eye reading, and a Scout class that finishes early can try it too.

**The data sheet.** Once the team has reported the eye, right or wrong, the judge hands over eight points, one every two hours. Each row has the time, latitude and longitude in degrees and minutes, wind speed in km/h, pressure in millibars and sea surface temperature in degrees C. It comes on a USB-A thumb drive as a .csv and an .xls, and on paper ([2027 RANGER Manual, p. 38](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=39)). The manual prints a sample sheet that starts at 30°13'N, 76°35'W.

**The tool.** The [Hurricane Map Tool]({{ '/rov2027/maptool/' | relative_url }}) is one page where students do all of it: type or paste the eight rows, see the points plotted with each one's wind speed and the Saffir-Simpson key, and write their own AI prompt beside their data. It also saves a .kml that opens in Google Earth. Nothing is stored, so students download what they want to keep. Its checklist follows the three scored items, so a student can see what a judge will look for.

{% include maptool-embed.html view="plot" query="&example=1" title="The data sheet from the manual, plotted in the Hurricane Map Tool" height="560" width="1100" %}

**A caution about the tool.** The manual names Google Earth, ArcGIS Earth, NASA WorldWind and Marble, and says another program is allowed ([Ranger p. 38](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=39)). I have not asked MATE whether a page like ours counts. Until someone does, a team that wants to be safe should open the .kml in Google Earth and show the judge that.

**The period (about 50 minutes).**

1. **By hand first (10 min).** Put the first three rows of the manual's sample on the board as decimals and have students plot them on a grid. They have done this on page 1. Ask what the storm is doing.
2. **Degrees to decimals (5 min).** Slide 22. Minutes divided by 60, and west is negative. This is page 2, question 5, again.
3. **Plot all 8 (15 min).** Students open the tool and type the eight rows from the printed sheet. Make them type it once, so they see what a mistyped row does: the box turns red, or the storm lands in the wrong ocean. Then switch between Flat and Projected and talk about why the track bends differently. That is the curved-map sheet again.
4. **Wind speed and the key (5 min).** Each dot is colored by its category and labeled with its wind speed. The manual says one map can satisfy both the plotting and the detailed-track items (p. 40), and this one does.
5. **Predict (15 min).** Students press the straight-line guess and then argue about it, because a hurricane curves. Then each team writes its own prompt. The data sheet is printed as CSV text under the box, ready to paste. There is an example prompt behind a button, for after they have written theirs.

**Test your rules (about 30 minutes, no AI needed).** An AI's prediction leans on what you tell it, so students should check what they would tell it. Slide 26.

1. In the tool, pick a storm and fill in the first 8 readings.
2. Predict four more points by hand. Write down the rules used to choose them.
3. Tick "Show what really happened" and compare. Which rules failed, and when?
4. Try the same rules on a second storm. Keep the ones that hold up, and put them in the prompt.

An AI may know these storms from their dates, so ask students whether it predicted or remembered. Taking out the time column is one thing to try.

{% include maptool-embed.html view="predict" query="&example=1&guess=1" title="A straight-line guess and the AI prompt in the Hurricane Map Tool" height="560" width="1100" %}

**The AI step.** The manual asks for an AI-generated graphic of the predicted path, with at least four estimated points past the last one (p. 41). Which AI tools students may use at school is not settled. Until it is, students can predict the path by hand and write the prompt, and run it at home or at the competition. The tool never calls an AI itself.

**Slides.** Slides 21 to 27 of [the slides]({{ '/rov2027/find-the-eye-slides/' | relative_url }}) are the Ranger day, marked with a small R. Slides 24, 25 and 27 hold the live tool.

Sources: [2027 SCOUT Manual, MATE ROV Competition, Task 2.2, p. 24](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf#page=25). [2027 RANGER Manual, Task 2.3, pp. 37 to 41](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20RANGER%20Manual%20Final_w_CoverPage.pdf#page=38). Paraphrased. Slide photo: Hurricane Lane from the International Space Station, August 21, 2018, NASA, public domain, via Wikimedia Commons.
