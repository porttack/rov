# rov (common ROV material)

Jekyll site for what is common to every MATE ROV competition: running a
program, skills, safety, training decks. Readers are students (grades 6 to 12),
mentors and other teachers who may reuse it. The author is the classroom
teacher.

Shared rules (voice, working rules, ports, keys, school filter) are in
`~/.claude/CLAUDE.md`. This file adds what is specific here.

## The family of sites

| Repo | Address | What it holds |
|---|---|---|
| `porttack/rov` (this) | rov.porttack.com | Common ROV material; links to the others |
| `porttack/slvrov` (`../slvrov`) | slvrov.porttack.com | The SLV program: calendar, newsletter, year view |
| `slvusd/ros2lab` (`../macros2`) | rovsim.porttack.com (planned) | The simulator and ROS 2 setup |
| `learn` (`../learn`) | learn.porttack.com | CS pathways; ROV pages move here from there |

`slvusd/slvrov` (`../slvrov-team`) is the students' GitHub project board and
robot-code home. It is not a website and not related to the repo above.

Link between sites by address, never by copying. Take every cross-site address
from `_config.yml` (`site.data` or a variable), so a later domain change is one
edit.

## Status and what is planned

New, empty apart from README, LICENSE and this file. **Not yet published:**
`rov.porttack.com` is added in GitHub Pages only after slvrov.porttack.com has
settled. Do not add a `CNAME` file before the author says so.

Moved here from `learn` on 2026-12-13: the Scout
Journey (`/rovmate/`; generator `tools/build_rovmate_library.py`, input in the
gitignored `attic/angelfish/`), ROV 2027 (`/rov2027/`: lessons, slides,
worksheets, the Hurricane Map Tool and Path Practice; `tools/build_landmap.py`
makes `rov2027/land.js` from Natural Earth data, and
`node tools/check_hurricane_practice.mjs` checks the generator), the RANGER 2027
Navigator (`/ranger2027/`, its own section below), the inventory
(`/resources/`) and ROV Robotics (`/rovrobotics/`, the unused studio program,
kept as an archive; 40 lesson cards and 13 studio pages, mostly drafts). Its
**sprint calendar and the pages about how the SLV class runs went to `../slvrov`**
(`/sprints/` and `/studio/`: the class and the team, how the studio works, why the class
runs this way, daily and sprint rhythm, deliverables, status report, signoff sheet,
independent contractors), because they describe one class's schedule and rules. The
lesson cards and the general pages (what a lesson card is, waterfall and agile, the
Python ladder) stay here, and the old addresses here forward to slvrov. Keep `resources.md` current when something
moves or a status changes.

**Kept on learn, loaded from there.** The float lessons use learn's Argo data
(`assets/js/cs50psets/float-data.js`, `float-sim-data.js`), one photo and the
CS50 Profiling Float pages, all by full `https://learn.porttack.com/` address.
If those files move on learn, these pages break. `assets/js/unplugged/rng.js`
and `generator-shell.js` are copies, because the practice generator imports
them as modules.

The old `rov.porttack.com/calendar/`, `/newsletter/` and `/year/` are in
parents' emails. This site must carry redirect pages for them to
slvrov.porttack.com for as long as those links circulate.

## Layout, styles and standards

- The hamburger menu on every page (like learn.porttack.com's) is `_includes/site-menu.html` (called from the local `_includes/header.html`), its links are in `_data/site_menu.yml` (`external: true` marks a link that leaves this site) and its CSS is at the end of `assets/main.scss`. Add a new top-level page there. Standalone pages (slides, worksheets, organizers) have no layout and no menu.
- ROV 2027 lessons are the `rov2027` collection (`_rov2027/`, address `/rov2027/<name>/`, layout `lesson`). There is no `/rov2027/` index (removed 2026-12-14, the user: a launch page makes the site deep). The lists are `/2027/scoutlessons/` and `/2027/rangerlessons/` (`2027/scoutlessons.md`, `2027/rangerlessons.md`; the year is in the address because the lists change every year, and `/2027/` is left free to become an aggregator later), both built by `_includes/class-lessons.html` from a lesson's `classes:` front matter. `code: "2.3 / 2.4"` means Scout 2.3 and Ranger 2.4 (Scout first); a plain code is the same in both. Each entry shows Teach (lesson plan, slides) and Students (worksheet); a Ranger page uses `slides_ranger` when a lesson has one.
  Slides and other self-contained pages are plain files with a `permalink`. The old "Why We Float" lesson was
  retired on 2026-12-13 (its addresses under `/lessons/` forward to the 2027 float lesson); there is no
  "core lessons" collection now. If one returns, add a collection and a `pathways.yml` entry.
- `assets/main.scss` is minima plus a slice of `learn`'s stylesheet (lesson
  page, notes page, callouts, print rules), copied because two sites cannot
  share Sass. When a lesson needs a class that is missing, copy that rule from
  `learn/assets/main.scss`.
- **Standards alignment stays on learn.porttack.com.** The author wants no
  duplicate of the data or the widget. When a page here needs the widget, load
  it cross-origin the way `porttack.com/_includes/standards-alignment.html`
  does (learn serves the carrier JSON with `access-control-allow-origin: *`).
  The carriers are edited only in `learn/_standards/carriers/`. Links to the
  MATE map and other standards pages go to learn by full address.

## RANGER 2027 Manual Navigator (`ranger2027-src/` source, `ranger2027/` built output)

**Hidden (the author, 2026-12-28).** No page on this site links to it "for now"; the address still works. Do not add links back unless the author says so.

Moved here from learn.porttack.com on 2026-12-13 (same path, `/ranger2027/`; learn now forwards). The notes below came with it.

A static study aid at `/ranger2027/` for the MATE ROV Competition 2027 RANGER class (started 2026-11-30, the user: students may NOT use AI, so all AI work happens at build time and the published site has no models, API calls or tracking; search runs in the browser with MiniSearch). Vite + React + HashRouter, plain static files. **`ranger2027/` is generated output: never edit it by hand, rebuild with `cd ranger2027-src && npm run build` and commit it.** `ranger2027-src/` is in `_config.yml` `exclude:`; `node_modules/`, the generated `src/data/` and `data/extracted/` are in `.gitignore`. No Actions workflow. Linked from the home page and the inventory. **Read `ranger2027-src/README.md` before working on it.**

- **Licence rule, the one that matters:** the manuals (in `attic/`, gitignored) are CC BY-NC-ND 4.0, so **no manual text is published**: only our own paraphrase with citations, quotes under 25 words. `ranger2027-src/data/extracted/` holds the manuals' text for checking, is gitignored, and is never bundled. `tools/check_content.py` fails on any 12 word run copied from a manual, and `tools/check_bundle.py` (part of `npm run build`) re-checks the built files, outside URLs, network calls and file names starting with `_` (Jekyll would drop them).
- **Content** lives in `ranger2027-src/data/content/` and is regenerated from `qa.py` + `qa_b*.py`, `rules_src.py`, `changes_src.py`, `tasks_src.py`, `tables_src.py`, `glossary_src.py`, `projects_src.py` and `decks_src.py`; edit those, not the `.json`. Counts at 2026-12-01: 303 Q&A, 92 rules, 122 changes (2026 vs 2027), 52 task items, 12 tables, 48 glossary terms, 8 pair projects, four slide decks (`#/slides/tasks`, `subsystems`, `changes`, `planb`; 24 + 56 detail slides for Plan B, built from `plans/plan-b.json` in `decks_src.py`). Run `python3 -I tools/check_content.py` (must print no ERROR) and `node tools/search_test.mjs` before building.
- **Citation format, everywhere (site, slides, replies about the manuals):** document name, **printed** page number (never the PDF index, which is printed + 1 for the manuals because of the cover), manual section, and rule ID if any, e.g. "2027 RANGER Competition Manual, p. 76, §3.3.3 Current, ELEC-009R". Every citation carries a `find=` phrase (8 words at most) that the checker must find on that printed page, including citations nested inside `rules`, `verified` and slides. A rule's first line is often on a different page than the fact, so cite both pages.
- **Do not trust "New/Note for 2027!!!" labels.** MATE marks carried-over text that way (the FLA fuse method, the 30 cm fuse rule, IP-30 covers, attached Powerpoles, NiMH-only float batteries, the AI note, the 25 page limit were all already in 2026). Diff against the 2026 manual before calling anything new. Truly new in 2027: no hand lifts or levers, MECH-009 and MECH-010, the HDMI splitter, the float relief valve and stopper change, lasers banned, size scoring (60 points), one pool venue with two attempts.
- **Plan the work** at `#/plan` (the old `#/breakdown` redirects). The user (2026-12-01) did not want it called "team options": the goal is for the A-Team to work out on their own that they need more help than they have, **so never tell them that**. It is a planner: students enter team size, hours per person per week, and for each design and each of 14 deliverables a person and their own hour estimate; the page shows capacity, estimated hours, who carries what, and the manual's own people count at the event (at least 3 at the ROV station plus 2 at the float, OPER-007). No default numbers, no verdict colors or "too much" wording, nothing stored (state is in the address). The manual gives no hours, so never invent any.
- **Plan B** at `#/plans/b` (the old `#/plans` and `#/plans/a` redirect). The user (2026-12-01) wants to present "Plan B the way I see things, with data that validates it", for their own thinking and presenting. **Do not compare it with another plan** (a Plan A and a comparison page were built and then removed on request; the 12-design version is in git history, commits 27ff553 and 4875236). 13 designs B1 to B13 with the teacher's own summaries kept as written plus a scope; each design shows cited lines of what the manual says (`evidence`), then points by design, a points-priority list, steps, props, and "what this plan leaves out" (workmanship 50, corporate responsibility 20, the two items the teacher named unassigned, fluid quiz, deck jobs, simulator, rubrics, regional differences). **The scored items live once in `tasks.json`; the plan only references item ids** (`data/content/plans/plan-b.json`, from `plans_src.py`). Itemized points add to 800 against the manual's stated 805, and the whole gap is Task 1 (steps 120, stated 125): ask MATE, do not "fix" it. The evidence lines are Claude's wording of manual facts; the user should read them. Open manual questions: Task 1 125 vs 120, and the cargo payload insert pipe called 2 inch on p. 41 and 1 inch on p. 42. The pair-projects deck stays unbuilt.
- **Autonomy** at `#/autonomy` (+ `/autonomy/species`, `docking`, `surfacing`, `float`; added 2026-12-06, the user: "a new section of this website specifically about what wants to be autonomous in 2027"). `autonomy_src.py` -> `autonomy.json`. The manual scores autonomy in exactly three 2027 tasks (species in a video 20 vs 10, cargo docking 20 vs 10, surfacing after losing communications 20 vs 10 vs 5); docking and the loss of communications test are NEW in 2027 (2026 had photogrammetry, crab image recognition and the float transmitting data instead). The word means something different in each task (who may start it, hands-off rules), which is the page's main point. The float is NOT called autonomous by the manual (it says "operate independently"), so that is marked as the author's reading; the four "what looks suited" candidates are marked **judgment**. Never state a judgment as a rule. Cited statements are checked like the rest; overview numbers are computed from `tasks.json` and tested.
- **Student pages never show the teacher-only review notes** (`verified` in `projects.json` is dropped by `tools/build_data.mjs`). Teacher notes are `ranger2027-src/PROJECTS-REVIEW.md` (the user's pair-projects doc checked against the manual, the gaps no pair owns, and the manual's own possible errors) and `ranger2027-src/REVIEW.md` (what to check first). Both are generated (`tools/make_projects_review.py`, `tools/make_review.py`); the user's own doc in `attic/` is never edited.
- Dev server port **4013** (`npm run dev`), verification server **4015** for this repo, never 4000. `puppeteer-core` is for scratch testing only and is not a dependency.
- **Not done yet:** the real MATE PDF addresses in `config/pdfs.json` (still TODO, so citations are plain text, not links), the pair-projects slide deck (waits on the user's review of `PROJECTS-REVIEW.md`), and the open questions for MATE listed in `REVIEW.md` (Task 1 stated 125 points but its items add to 120; marketing display 60 vs 50; the float Game Plan points).

## The mentor line (MATE's rule about adult help)

MATE's rule (2027 SCOUT Manual p. 43, 2027 RANGER Manual p. 87): adults "limit their input to educational and inspirational roles". Adults
"should teach and advise students about design, electronics, software, and construction, but not complete the work for the students."
Teachers, mentors and parents may give advisory input but may not work on the ROV, "including writing or editing software code". If judges
see more than an advisory role they may deduct points or disqualify. The author is a teacher and mentor of a competing team and wants no
question from MATE about it. Claude cannot rule on where the line is; the author, or MATE and the regional coordinator, decide.

Working rules for anything written here that a student might read:

- Teach the science, math and computing behind a task (density, turbidity, pressure, coordinates, precision and recall, control ideas). Explain
  what the manual says and what it scores. That is the educational role.
- **Ideating is fine; answering is not.** MATE wants students to evaluate alternatives and justify their choices, and its own overview
  material shows a capable vehicle. Offering a menu of ideas helps them ideate. So when a page touches how a team might do something (hold a
  prop, take a sample, notice a lost link, use a camera), do it like this:
  - Students propose their own first. Show the menu second, so it does not anchor them.
  - Offer three or more alternatives, and at least two. Include one unobvious one (for example, "push it" or "no mechanism").
  - Say "add your own", and do not rank the options or call one the best.
  - Ask them to choose one and say why. The engineering presentation will ask the same.
  - One named mechanism, alone, on a student page ("the gripper", "a syringe", "the watchdog") is a single answer. Turn it into a menu or
    into a question.
- A worked example of one idea, on made-up numbers, is teaching when it is labelled as one idea among several.
- Never write code for the team's vehicle or float. Do not give a build order or a spec.
- Teacher-only text (speaker notes, answer keys, draft notes) is still on a public page. Do not rely on "hold back" for anything that would
  be a single answer.
- If new content would propose a design, an algorithm or a build detail for a competition task, flag it to the author before adding it.
- Advice to the author in conversation is advisory input to a mentor. It is not a spec, and it does not go onto a page for students.

Decisions so far (2026-12-14): the author judged that leading students toward an idea, with several alternatives on the table, is ideation and
not giving the answer, because they still choose, build and implement it. Applied to the Fumble, Seagrass, Solar, SGANT, Green Crab, Cargo
Docking, Technical Difficulties, Mid-water and Float Lab pages the same day. The syringe and pump wording was removed from the turbidity pages.
Open concerns and where they are: `todo.md`.

## Skill workbooks (work a student can do outside class)

One per competency on `competencies/checklist.html`, modeled on the general idea of Scout merit badge workbooks
(looked at 2026-12-27: http://usscouts.org/mb/worksheets/list.asp). Those are copyrighted by the U.S. Scouting Service
Project and the requirements by BSA: **never copy their wording, requirements or layout files**. Write our own.
First example: `competencies/workmanship-and-workspace-workbook.html`.

**Length.** As long as the skill needs; the two page limit does not apply to workbooks (the author, 2026-12-27). Print
front and back, so end on an even page. Check for clipping with a headless print-to-PDF.

**Shape.** Name and date started (no team: teams may not be set). A short note: filling it in does not earn a skill, a
mentor signs after seeing it done. **About four numbered sections**, easiest first, each with one "Show a mentor" line
that covers several checklist lines (the author: too many sign-offs and sections otherwise). Any mentor can sign. A
star item for teaching someone with EDGE. A line for an adult at home.

**Binders.** Printed on both sides and hole punched: the left page of each sheet has a wider inside margin
(`.sheet.odd` / `.sheet.even`). Do the same on any two sided Scout printable.

**Kinds of question, mix at least five:**
- **Explain or describe** in your own words, ideally to a named person ("explain to an adult why...").
- **Show or demonstrate**: done in front of a mentor, not on paper.
- **Find out**: read a manual page, or ask a trusted source and write down which.
- **Look around**: inspect a room or a robot with a short checklist, list what you found and how to fix it.
- **Hazards**: for each, how to spot it, how to prevent it, what to do if it happens.
- **Draw a plan or diagram** of something real (a room, a pool deck, a circuit).
- **Define terms** in your own words, a few, not a long list.
- **Keep a log** over several days or sessions, then say what it showed.
- **Ask someone**: a short interview with an adult who uses the skill, then retell it.
- **Do ONE of these**: give a choice of two or three, so students who dislike writing can draw, build or present.
- **Make or plan** something small, and say what you would change.

**Links.** It will be printed, so say at the top which web address has the clickable version, and give the address of its competency page.

**Rules.** Give writing room in proportion to the answer. Do not print answers. Cite manual pages. Nothing risky at home:
no cutting, soldering, opening or plugging in without the teacher; say so on the page. The mentor line still applies: a
workbook asks students for their ideas and never supplies a design for a competition task. First aid and safety facts
come from a source the student looks up, not from us. The sheet does not ask them to name it (the author, 2026-12-27). No personal or family details the student would not want collected.

## Scout: general material and the season

**Where competencies live (the author, 2026-12-28).** `competencies/` (`/competencies/`): the overview, one page per competency, each workbook at `/competencies/<name>/workbook/`, and the competency checklist. They are not only Scout's: other classes may add checks. Sessions, room sheets and slide decks stay in `scout-curriculum/`. Old addresses were not forwarded.

**Drafts (the author, 2026-12-27).** Every competency page and workbook except number 1 carries a draft sticker until the author clears it: `draft: true` on a page, `<span class="draft">DRAFT</span>` in a workbook or deck title.

**Competency pages** (`competencies/<name>.md`): start-here link to the workbook, safety box, the checks (purple),
lessons, watch and read, do it, go further, then an open blue 2027 box from `_includes/season-2027/competency-N.md`.
Every such box ends with what Ranger adds or changes, or says that nothing is added for Ranger (the author, 2026-12-27).
**Manual page numbers are links to that page** (`#page=` printed + 1), here and in workbooks and session plans.
Each uses `layout: competency` (icons after the title, listed in `_data/competencies.yml`), sets `competency: N` and includes `competency-nav.html` first; add a new page to `_data/competencies.yml` so the previous and next buttons find it.

**Words (the author, 2026-12-27).** **MATE skills** are MATE's nine ROV and nine employability skills. **Competencies**
are our ten (Software and systems added 2026-12-28). Ocean and mission is not one of them (2026-12-28): its checks are season material, under "This season". **Checks** are the lines a mentor watches and dates: ● every Scout, ○ going further, ◇ Ranger. There is one checklist for all classes. Do not call ours "skills". The pages are
`/competencies/` and `/competencies/checklist/`.
**Colors:** green is MATE ROV skills, orange MATE employability skills, blue this season, **purple (#6b3fa0) our
competencies and checks**. A yellow highlight marks MATE items that are not in our checklist.

The Scout sessions, skills and workbooks are meant to be used again next year. Keep what belongs to one season (tasks, props,
theme slides and organizers) apart from the general skill material, and put it in the year column on
`competencies/index.md`. There, "Slides" means the author's own decks and "MATE slides" means SeaMATE and AngelFish
decks (the author, 2026-12-27).
Each session plan (`session-N.md`) is written to work any year; its ocean opener, tasks, manual pages, rule limits and their
answers are in `_includes/season-2027/session-N.md`, which the plan includes, so it still reads as one page. Each plan opens with "1. Skills" (lines quoted exactly from the skills checklist; change both together; the skills deck `competency-slides.html` repeats the skills page's lines, so change it too; each check counts toward one MATE ROV skill, recorded in the private gradebook's MATE map; no icons on the check lines, the author, 2026-12-27) and "2. This season". Ocean and mission lines go under the season. A session link to our own deck carries the slides to show (`?slides=1-8,14`). A new season gets a new folder, and no 2027 fact goes back into a plan. Plans set `session: N` and `draft: true` and include `session-nav.html` (breadcrumb, previous and next; names in `_data/sessions.yml`). Each student sheet's screen-only toolbar has the draft label and the same links.

## Privacy

`privacy.md` (`/privacy/`) says what this site loads and stores: nothing stored in the browser, no cookies, forms or
analytics, React and Babel from unpkg.com on the slide pages, and some files from learn.porttack.com. **Change that page
first** before adding a form, analytics, a video embed, browser storage or a new outside host. It was written from an
audit on 2026-12-13; re-run the check (every `<script src>`, `<link href>`, `<iframe>`, `fetch(` and `localStorage`) when
a new kind of page arrives. The FERPA and children's wording is a legal claim copied from learn; the author owns it.

## Licensing, the part that is expensive to unwind

- **Never mix sources on one page.** A page is entirely original or entirely
  adapted from one source. Each page declares `source:` in front matter and the
  layout renders its attribution footer; do not hand-write attribution.
  **One exception (the author, 2026-12-27):** `scout-curriculum/buoyancy-slides.html` mixes our slides with
  MATE's ROV Buoyancy slides (captured pictures) and puts our text on MATE's slide background. Both are
  CC BY-NC-SA 4.0. It keeps MATE's licence slide, which says what was changed; keep that slide, and give its
  number in any `?slides=` link to the end of the deck. No MATE logo on our slides.
- **MATE's AngelFish slide decks are CC BY-NC-SA 4.0.** Checked 2026-12-13 in
  the saved decks themselves: each carries "Educational Resources by MATE are
  licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0
  International License" and asks that the licence slide be kept. Adapted
  pages stay under it (`source: mate-angelfish`). The Google Docs and PDFs in
  the guide have **not** been checked for the same notice, so they are linked
  to, never copied.
- **MATE competition manuals are CC BY-NC-ND 4.0.** Never publish their text.
  Paraphrase with citations, quotes under 25 words, cite the **printed** page
  (the PDF index is printed + 1). Citation format: document name, printed
  page, section, rule ID. The manuals live in `attic/`, which is gitignored
  and must stay out of every commit.
- **"New for 2027" labels in the manuals are unreliable.** Diff against the
  previous year before calling anything new.
- **MATE's skill icons** (`assets/img/mate-icons/`) are used with MATE's permission (the author, 2026-12-28). Credit them with the CC BY-NC-ND 4.0 link and "used with permission". The permission covers the icons, not manual text.
- Original content is CC BY-NC-SA 4.0, code is MIT (see `LICENSE`). No ads,
  sponsor logos or donation links on teaching pages; team fundraising belongs
  on slvrov.

## Safety

Anything that touches thrusters, power or water gets a safety callout. Water
and mains-adjacent power near teenagers is the real risk, not a syntax error.

## Content conventions

- Front matter: `layout`, `title`, `source:` (`original` or a source id).
- No em or en dashes in original student-facing prose (not in code, not in
  adapted text, which keeps its source's own dashes).
- Plain, direct, second person, short paragraphs. Why before how.
- **Scout and Ranger get separate decks.** The three task summaries are split (`taskN-summary-scout-slides` and `taskN-summary-ranger-slides`), and a Ranger deck marks a step Scout also has with a blue **S** badge (the match is by step name, and the points can differ). R means Ranger only, S means Scout only on the lessons list; do not use R for "has a Ranger extra".
- Slide decks support the arrow keys, space and **a left or right swipe** on a touch screen. The down arrow (the "More" slides) is for rare extras: use it sparingly, and not at all in a deck a class will run start to finish. Do not hide something a student needs behind it. Keep these behaviours when copying a deck.
- Slides are one self-contained page: big type, few words, speaker notes
  hidden by default and in the `?outline=1` print view. Printables are US
  letter, two pages at most (skill workbooks excepted, see below), name/period/date at the top, answer key kept off
  the student sheet. Check page counts with a headless print-to-PDF.

## Local

Jekyll with the `github-pages` gem and minima theme. Verification server on
port 4012 (learn uses 4010), never 4000: `bundle exec jekyll serve --port 4012`. Stop only a
server you started.

Before moving content here, run the build and check the pages in a browser
the author has already looked at. Commit only the files for the task.
