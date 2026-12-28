# rov: todo and concerns

Not published (listed in `exclude` in `_config.yml`). Updated 2026-12-14. Locations are files in this repo unless another repo is named.

## Concerns

### 1. The mentor line (MATE's rule about adult help)

The rule and how we apply it are in `CLAUDE.md`, "The mentor line". MATE: adults "teach and advise" but do not "complete the work for the
students" and may not write or edit the vehicle's code (2027 Scout Manual p. 43, Ranger Manual p. 87). Our test: ideating with three or more
alternatives is fine, a single named answer is not, and no code or spec for their vehicle.

**Fixed 2026-12-14 (single mechanisms turned into menus or questions)**

| Where | What it was | Now |
|---|---|---|
| `rov2027/fumble-slides.html` (plan slide) | "a hook, a net, a gripper?" | a menu with "something else" |
| `rov2027/seagrass-slides.html`, `seagrass-worksheet.html`, `_rov2027/task-1-seagrass-light-and-clear-water.md`, `assets/img/rov2027/prop-seedling-grab-points.svg` | "the gripper" | "the vehicle"; a menu offered after students propose their own |
| `_rov2027/task-2-solar-panel-pit-stop.md`, `rov2027/solar-panel-slides.html`, `solar-panel-worksheet.html` | "a hook on your vehicle's arm", "hook, gripper" | a menu, "one other way" |
| `_rov2027/task-2-sgant-call-in-the-play.md` | "your vehicle's gripper" | "your way of holding the SGANT" |
| `rov2027/crab-slides.html`, `_rov2027/task-1-european-green-crab.md` | "a hook or gripper" | a menu |
| `rov2027/cargo-docking-slides.html`, `cargo-docking-worksheet.html`, `cargo-docking-organizer.html`, `_rov2027/task-2-cargo-docking.md` | the steering formula as "the rule" | idea A and idea B among several; a person driving is another; no Python suggestion |
| `rov2027/technical-difficulties-slides.html` (slides 8, 13), `-worksheet.html`, `-organizer.html`, `watchdog-timeline.svg`, `_rov2027/task-2-technical-difficulties.md` | "needs a watchdog" | four ideas for noticing, one drawn; no build order; no Python suggestion |
| `_rov2027/task-1-midwater-you-make-the-call.md` (going further) | "a threshold program in Python" | two or three approaches to compare |
| `rov2027/float-lab-slides.html`, `float-lab-organizer.html` | "Hook a sensor to a Pico" | "Read a sensor" |
| turbidity pages: `rov2027/seagrass-slides.html` (slide 10), `seagrass-lab-slides.html`, `cloudy-water-organizer.html`, `assets/img/rov2027/turbidity-two-ways.svg`, `_rov2027/task-1-cloudy-water-lab.md` | "a syringe or pump" | removed; the two ways are a question about alternatives |

**Still open (the author's call)**

- Cargo Docking: the steering formula and the made-up numbers (`cargo-docking-worksheet.html` Part 3, `cargo-docking-organizer.html` Part 4, slide 12). The author judged ideas of this kind acceptable. If a judge asks: students still choose, implement and justify it.
- Technical Difficulties: the watchdog as the one worked example (slide 8, worksheet Part 3, organizer Part 3).
- Cloudy Water Lab: the Pico photoresistor code snippet (`_rov2027/task-1-cloudy-water-lab.md`, "Give cloudiness a number"; slide 8; worksheet page 2; organizer). It is a classroom example, but a student could reuse it for the turbidity sensor.
- Water column slides, last slide: a link to a learn problem, "Write a float's brain and its judge in Python" (`rov2027/water-column-slides.html`). It is a simulation exercise, not the team's float code.
- Crab worksheet page 2: a Python loop for the trapping model (`rov2027/crab-worksheet.html`). It is a model, not vehicle code.
- Mid-water slide 11 lists detection features (brightness, size, color, movement). It is already a menu.
- Everything marked "teacher notes" (speaker notes, answer keys, draft notes) is on a public page. Do not rely on it to hold back a single answer.
- Advice given to the author in conversation (hook mounting, a sampler, where to put a probe) is not on any page. Keep it that way.

### 2. Facts to check against the manuals

- Ranger Task 1 lists 125 points but its items add to 120 (Task 1.1 is 50, 1.2 is 25, 1.3 is 45; see `_rov2027/task-1-summary-where-the-points-are.md`, `deep-sea-relay-*`, `task1-summary-*`). Task 2 (155) and Task 3 (70) add up. I wrongly said Task 2 did not add up on 2026-12-14; 2.6 is 30, not 25. The Ranger summary organizers leave Task 1 totals off for this reason.
- Ranger cargo payload: the manual's text calls the payload's pipe 2 inch in one place and 1 inch in another (`_rov2027/task-2-cargo-docking.md`, draft notes).
- Cargo Docking, worksheet Run E (a pilot touches the controls during an autonomous attempt, then flies it in by hand) is scored 10: the author's reading of the manual is not confirmed.
- Scout node: the Scout manual text mentions a milk crate (`_rov2027/task-1-deep-sea-relay.md`). It looks like a leftover from the Ranger text.
- How to collect a turbidity sample, and what a vehicle may carry up: not in the manual. Ask MATE or the regional coordinator before building anything.
- The turbidity sensor may be an independent sensor (Ranger p. 61, rules p. 74): surface powered, 12 V, 3 A, a SID.
- Ranger Technical Difficulties is Task 2.6. The Ranger text and the watchdog timing in our pages are made up (the sheets say so).

### 3. Prop pictures are guesses

MATE's 2027 prop building instructions are not out yet. Every prop drawing is labelled as a guess; recheck all of them when MATE publishes. The 2026 Scout instructions (in `attic/` of `learn` and `macros2`, CC BY-NC-ND) were used as a model for the seagrass and seedling tees, the Scout sensor and the connector. Drawings: `assets/img/rov2027/prop-*.svg`, `layout-*.svg`, `placement-in-or-out.svg`, `solar-*.svg`, `sgant-slot-lock.svg`, `fumble-sequence.svg`, `cargo-camera-view.svg`, `float-*.svg`, `turbidity-two-ways.svg`.

Known stale art: `rov2027/seagrass-worksheet.html` has an inline drawing of the seedling grab points that still shows the old dense-blades seedling, not the redrawn one.

### 4. Videos nobody has watched

Embedded from YouTube; only checked that they can be embedded. Watch and correct the slide bullets before using.

| Lesson | Video id(s) |
|---|---|
| Seagrass | `OVw3HgxwsLM` (Washington DNR eelgrass meadow) |
| Green Crab | `LV-ZeeZad4w` |
| Mid-water | `Aqyk30L3E1A`, `jwt_JU3lhSo` |
| Find the Eye | `ZP2Nj9gcWq8` |
| Deep Sea Relay | `mlV7C7klUV0`, `lMfnwZiPp2s` |
| Solar Panel Pit Stop | `5Hvmv1VFRkE` |
| Orbital Fumble | `1vXdRUIZ_EM`, `8qB-tvEnVrU` |
| Cargo Docking | `yGB5lNmKfeM` |
| SGANT | `ScAtmwgIXwU` (which spacewalk it shows is unconfirmed) |
| Zero-G seminar | `ipyaOQ3Jg-k` |

### 5. Draft status and voice

- Every lesson is `draft: true` (set for the collection in `_config.yml`). The seagrass lesson was reviewed on 2026-12-14; what is left is in its draft notes: watch the video, read the notes and key in your own voice, try it with students.
- Every lesson has "DRAFT NOTES" in an HTML comment. All wording is Claude's until the author rewrites it in his own voice. None of it has been taught.
- No standards are on these pages. Alignment belongs in the learn repo's carrier files.
- Slide decks, worksheets and organizers are separate pages with no shared template, so they carry no Draft mark. The lesson page banner says so.

## Todo

### Possible Ranger lessons

- **Float Lab** (`_rov2027/task-3-float-lab-diver-and-thermocline.md`, with slides, worksheet and organizer): a condiment packet Cartesian diver and a layered warm and cold tank. Taken out of the Scout pages on 2026-12-27 (not in the manual, no points). Neither activity has been tried. Related for Ranger: a float that changes its volume earns more points, and the float records temperature with depth.

- **The hurricane map format.** MATE's Competition Class pages list "Hurricane eye latitude/longitude practice examples" under Product Demonstration Resources, but I could not find or open them (no link in the text of either page). Look at them to see whether the map has minute marks or only degree lines, and whether a ruler is allowed, then correct the Find the Eye lesson's "What the map might look like" section and the practice generator's map styles (`assets/js/rov2027/hurricane-render.js`, the "The map" option).
- **MATE at the NBL, and the years (2026-12-15).** The 2027 manuals say earlier space-themed tasks were staged in the NBL pool (Scout p. 7, Ranger p. 9) but give no year. Web pages I found but did not open say MATE's international competition was at the NASA Johnson Space Center NBL in 2005 (June 17 to 19), 2011 (June 16) and 2016 (June 23 to 25), with 2006 planned; the list may be longer. Used in the Zero-G seminar slide for paragraph 7, the overview deck's space slide and the Task 2 summary lesson, with a NASA photo (public domain). Ask MATE for the years before telling students. Could also use it in the Orbital Fumble, Cargo Docking, SGANT and Solar lessons.
- **Float pictures.** The overview deck now shows an Argo float on a ship's deck (CC BY 4.0, Antti Leppänen). The Water Column and Float Lab lesson pages still show an underwater deployment photo (`argo-float-deploy.jpg`); the author said the picture was not a good match for the floats he has seen.
- **New overview lesson (2026-12-15):** `_rov2027/start-ocean-problems.md` (task 0, shown first on both class lists as "Start here"), with `ocean-problems-slides.html`, an organizer and a worksheet. Its facts come from the background sections of the manuals (Scout pp. 5 to 17, Ranger pp. 7 to 19); the page numbers are from the text order of my copies and need checking in the PDFs. Watch for: the hurricane photo credit and the other photo credits on the slides, the 484 of 500 float count and the other numbers, and whether the Ranger background wording differs from Scout's. The lesson is science and story only (the mentor line). The R slides 7, 8 and 13 now carry the Secchi drawing, the transect drawing and a Hurricane Lane photo (checked in a browser: 7 and 13; not 8); slides 2, 3, 4, 6, 16, 17, 18 and 19 are text or a table.
- **R tags for Ranger-only material (author's request, 2026-12-14).** Done: the Plan tables, the R rows, the boxed R sections in the lesson pages, the R badge on Ranger-only slides, and the Materials rule (a list at the top only where materials are needed; a one-line for a calculator) in every lesson except the Zero-G seminar (no slides or points to table). Slide badges (`rangerOnly: true`) exist where a slide's kicker starts with "Ranger": Seagrass, Seagrass Lab (Cloudy Water), Deep Sea Relay, Solar Panel, Cargo Docking, SGANT, Scoreboard, Documents. Not done: per-slide R tags in the Green Crab, Water Column, Float Lab and Robots That Watch the Ocean decks (their Ranger slides are not marked), the R tag on worksheet and organizer parts for the lessons other than Seagrass, and the task summary decks. Each deck has its own copy of the template, so the badge code was copied into each deck.
- **Plan tables were built from the old "The period" paragraphs.** The manual references and points in them were added from the manuals' printed pages and not checked line by line. The Ranger Task 3 pages are given as pp. 46 to 53 (the list on p. 46, the notes after it); the lessons' own text cites pp. 48 to 53 and 49 to 53 in places. Minutes are the old plan's single numbers, not ranges, and are likely short for an engaged class. Find the Eye's slide numbers in its table are from the 25-slide deck's titles.
- **"One period" subtitles** were removed from all lesson subtitles on 2026-12-14. Check the body text for the same phrasing ("Allow about 30 minutes" in the self-study sections).
- Decide the PAUSE bars in the slide decks (the author wants to think about it). The newest decks (Technical Difficulties, the seminar) have none.
- Per-class worksheets: some sheets say "Scouts do parts 1 and 4" in the lesson text. Decide whether each class gets its own sheet.
- Move lessons from `/rov2027/<name>/` to `/2027/...`? The class lists are already at `/2027/scoutlessons/` and `/2027/rangerlessons/`.
- Per-class one-line descriptions on the Scout and Ranger lists (the shared ones mention Ranger on the Scout list).
- Organizers: all lessons except the Zero-G seminar have one. Some organizer blanks were added by hand after the generator ran (seagrass Part 8, cloudy water Part 7); the generator script is not in the repo.
- Update the simulator props where the author wants it (`macros2`, `nodes/rov_sim/web/missions/common/props2027.js`); the Scout sensor base, the crab trap size and what the claw and nose can grab were left alone.
- Photo or video for Technical Difficulties (none found); a breaker or plug video for Solar Panel Pit Stop (none found).
- Seagrass and cloudy water: try the salty-milk layer in a glass before class and adjust the amounts (the notes say they are a guess).

## Other repos (not this one)

- `learn`: the untracked `rov/resources.md` still breaks the local build; the privacy page does not mention YouTube in slide decks.
- `porttack.com`: a Google API key is still public in `aibias.html` and `aimodelcheck.html` and needs revoking.
- `working-in-python` (python.porttack.com): the privacy page needs `cd jb && ./build.sh`.
