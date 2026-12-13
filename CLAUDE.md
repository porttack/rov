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

Moved here from `learn` on 2026-12-13: Why We Float (`/lessons/`), the Scout
Journey (`/rovmate/`; generator `tools/build_rovmate_library.py`, input in the
gitignored `attic/angelfish/`) and ROV 2027 (`/rov2027/`: lessons, slides,
worksheets, the Hurricane Map Tool and Path Practice; `tools/build_landmap.py`
makes `rov2027/land.js` from Natural Earth data, and
`node tools/check_hurricane_practice.mjs` checks the generator). Still to move,
the author deciding what and when: nothing from `rov/` remains in learn except `rovrobotics` (the unused studio
pathway, left there as an archive). `resources.md` (the inventory of every ROV resource, `/resources/`) was moved and
rewritten on 2026-12-13; keep it current when something moves or a status changes. The `ranger2027` navigator is a Vite app with its own build and may want its
own repo.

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

- Lessons are the `lessons` collection (`_lessons/`, address `/lessons/<name>/`,
  layout `lesson`). Slides and other self-contained pages are plain files under
  `lessons/` with a `permalink`.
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

## Licensing, the part that is expensive to unwind

- **Never mix sources on one page.** A page is entirely original or entirely
  adapted from one source. Each page declares `source:` in front matter and the
  layout renders its attribution footer; do not hand-write attribution.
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
- Slides are one self-contained page: big type, few words, speaker notes
  hidden by default and in the `?outline=1` print view. Printables are US
  letter, two pages at most, name/period/date at the top, answer key kept off
  the student sheet. Check page counts with a headless print-to-PDF.

## Local

Jekyll with the `github-pages` gem and minima theme. Verification server on
port 4010, never 4000: `bundle exec jekyll serve --port 4010`. Stop only a
server you started.

Before moving content here, run the build and check the pages in a browser
the author has already looked at. Commit only the files for the task.
