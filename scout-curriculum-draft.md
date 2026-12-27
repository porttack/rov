---
layout: page
title: "Scout curriculum: first draft"
permalink: /scout-curriculum/draft/
---
<!-- DRAFT NOTES, delete before publishing.
Eric's words and choices (2026-12-26): the list of topics, the decision to group by high-level competencies, float as its own item, soldering being less important at Scout level, motor controllers for variable speed, requirements reading being called out, ocean and mission as its own category.
Claude's words: the wording of the outline, the core/stretch split, the coverage ratings, and these additions Eric did not name: thruster placement, hand tools, tether handling, comparing alternatives, build vs. buy, the test log, most of the ocean row and the float sub-items. The old ten competencies and the dot grid were Claude's first guesses from session titles, subtitles and clocks.
Checked: safety and float facts against the 2027 SCOUT Manual (printed pp. 4, 26-27, 33-47). Not read: MATE's "Expected Work Practices" tech bulletin, the SeaMATE pictures, narration and videos, and the 2027 lessons (titles only, so they have no column).
The X Academy workbook is in attic/ (gitignored). X Academy is a friend and Eric says he can use it as he wants (2026-12-26). Nothing is copied here yet. Its shared login and Wi-Fi password must never go on a page.
To do: Eric decides core vs. stretch (especially float autonomy and documentation), what "every student" vs. "the team" must do, and what counts as reaching a competency. Not linked from the menu or home page. -->

*Draft, not linked from anywhere. Change any of it.*

## Outline

Core is what a Scout should get to. Stretch is for those ready for more.

| # | Competency | Core | Stretch |
|---|---|---|---|
| 1 | Safety and workmanship | Deck and shop habits, setup and cleanup, no sharps, shrouded props, neat control box | Running the team's own inspection check |
| 2 | Electricity and wiring | Voltage, current, ground, conductivity, switches, fuses, system diagram (SID), crimps, Powerpoles, heat shrink, solder-shrink connectors, waterproofing, strain relief, tether | DC-DC (step-down only), power budget, soldering |
| 3 | Motion and control | Motors and thrusters, voltage reversal, motor controllers, variable speed with PWM, servos | H-bridge internals, physical computing |
| 4 | Mechanical and buoyancy | Frame, hand tools, buoyancy and trim, thruster placement | 3D design, fluid power |
| 5 | Testing and troubleshooting | Multimeter, finding a fault one step at a time, testing in water | Keeping a test log |
| 6 | Engineering process | Reading the manual and interpreting requirements, comparing alternatives, design and iteration | Project management, build vs. buy |
| 7 | Operating, teamwork and communication | Piloting, tether handling, team player, organization, presentation and speaking | Technical documentation, leading a demo run |
| 8 | Ocean and mission | Why each task exists, the real work it models, what the data means | Connecting a task to current research |
| 9 | Float | Ways to sink and rise, surface power and its fuse, the float's SID, temperature readings, a temperature against depth graph | A program that runs the profile on its own |

## The first sessions

Slides: [What you will learn]({{ '/scout-curriculum/competency-slides/' | relative_url }}) (students and families), [EDGE]({{ '/scout-curriculum/edge-slides/' | relative_url }}).

Four hours each. [Session 1 lesson plan]({{ '/scout-curriculum/session-1/' | relative_url }}).

| | 1. Predict and test | 2. Electricity and power wire | 3. Motor control and connections | 4. Requirements and design | 5. Build and diagram |
|---|---|---|---|---|---|
| **Goal** | Guess, measure, find out | Electricity they can measure | Variable speed, joints that survive water | Choose a design and say why | Frame, thrusters and tether together |
| **Ocean opener** | Floats | Seagrass and cloudy water | Working in space | Floats and the water column | Green crab or midwater |
| **Manual** | Task 1 | Scoring, inspection, power rules | Task 2, sealing, strain relief, fluid power | Task 3, one list of requirements | Documents, spec sheet, inspection |
| **Short lesson** | Weight, displaced water | Voltage, current, ground, fuse, meter | Motor controllers, PWM | Comparing alternatives | Reading and drawing a SID |
| **Hands-on** | Setup routine, measure, water test | Meter stations, reversing switch, crimps, solder-shrink, power wire | Variable speed motor, seal, strain relief, claws | Sketch, test on props, buoyancy table | Build, wire, draw own SID |
| **Extra** | Explain a missed prediction | Find a planted fault | Plot speed against stick position | Cartesian diver | Start the float |
| **Done when** | Predictions and results side by side | Each took a meter reading, wire passes | A motor runs both ways at varying speed | Requirements list and a design | Dry power-up passes, SID drawn |
| **Have ready** | Scale, water, sheets, power check | Meters, kits, connectors, heat gun | Motor controllers you have already tried | Manual pages, props or stand-ins | PVC, motors, tether, checklist |

Sessions 6 to 9: first water with the new robot, payload and float, then two practices.

## Where each one is taught now

"Taught" means there is real material, "thin" a mention, "outline" a Journey session not yet written.

| Competency | Earlier ten | Journey sessions | SeaMATE slides | X Academy workbook |
|---|---|---|---|---|
| Safety and workmanship | Yes, no cleanup | Taught (1, 4) | Taught, cleanup thin | Short safety list |
| Electricity and wiring | Yes | Taught (2-4) | Strong | Ohm's law, voltage drop, power budget, fuse, tether |
| Motors and reversing | Yes | Taught (3-4), on/off switches | Taught | Taught |
| Variable speed, motor controllers, servos | No | No | None found | Strong |
| Mechanical and buoyancy | Yes | Taught (2, 4) | Strong | Strong, with a buoyancy table and torque |
| Testing and troubleshooting | Yes | Taught (4) | Strong | Thin |
| Reading the manual and requirements | Phrase in "Design process" | Tagged in 1, no activity | Thin | None |
| Design, iteration, comparing options | Yes | Design cycle in 1 | Design cycle deck | Build first, then redesign |
| Piloting and tether handling | Yes | First flight in 1, outline (5) | Thin | Control layout, no practice plan |
| Presentation and speaking | Yes | Outline (10, 11) | None found | Mentioned only |
| Teamwork, organization, project management | Yes | Company naming in 2, outline (9) | For mentors | Small teams, thin |
| Ocean and mission | No | Thin (1), outline (11) | Older practice mission | None |
| Float | No | Outline (7, 8) | None found | None (has a temperature sensor lesson) |

## The earlier draft: ten competencies

<ol class="comp-list">
<li><strong>Safety and shop practice.</strong> Water and power together, tools, eye protection, a pool-deck routine.</li>
<li><strong>Tools and fabrication.</strong> Measure, cut, drill and assemble a frame that holds together.</li>
<li><strong>Electricity.</strong> Voltage, current, a switch, a fuse, reading a multimeter.</li>
<li><strong>Soldering and waterproofing.</strong> A joint that conducts, a seal that stays dry.</li>
<li><strong>Control and propulsion.</strong> A control box, a tether, motors that go the way you push.</li>
<li><strong>Buoyancy and fluids.</strong> Ballast, trim, hydraulics.</li>
<li><strong>Troubleshooting and testing.</strong> Find a fault one step at a time; test before you trust.</li>
<li><strong>Design process.</strong> Read the requirements, sketch more than one idea, build, test, change.</li>
<li><strong>Operating the ROV.</strong> Pilot, tether handler and spotter; run a mission task in the pool.</li>
<li><strong>Teamwork and communication.</strong> Company roles, documentation, a presentation.</li>
</ol>

## The earlier draft over the Journey, session by session

<table class="comp-table">
<thead><tr><th>Session</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th></tr></thead>
<tbody>
{% assign s = site.rovmate | where: "order", 1 | first %}
<tr><td><a href="{{ s.url | relative_url }}">1. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td></tr>
{% assign s = site.rovmate | where: "order", 2 | first %}
<tr><td><a href="{{ s.url | relative_url }}">2. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td></tr>
{% assign s = site.rovmate | where: "order", 3 | first %}
<tr><td><a href="{{ s.url | relative_url }}">3. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td></tr>
{% assign s = site.rovmate | where: "order", 4 | first %}
<tr><td><a href="{{ s.url | relative_url }}">4. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td><td class="dot">●</td><td class="dot"></td></tr>
{% assign s = site.rovmate | where: "order", 5 | first %}
<tr><td><a href="{{ s.url | relative_url }}">5. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td></tr>
{% assign s = site.rovmate | where: "order", 6 | first %}
<tr><td><a href="{{ s.url | relative_url }}">6. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td></tr>
{% assign s = site.rovmate | where: "order", 7 | first %}
<tr><td><a href="{{ s.url | relative_url }}">7. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot">●</td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td><td class="dot">●</td><td class="dot"></td><td class="dot">●</td></tr>
{% assign s = site.rovmate | where: "order", 8 | first %}
<tr><td><a href="{{ s.url | relative_url }}">8. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td></tr>
{% assign s = site.rovmate | where: "order", 9 | first %}
<tr><td><a href="{{ s.url | relative_url }}">9. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td></tr>
{% assign s = site.rovmate | where: "order", 10 | first %}
<tr><td><a href="{{ s.url | relative_url }}">10. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td><td class="dot">●</td></tr>
{% assign s = site.rovmate | where: "order", 11 | first %}
<tr><td><a href="{{ s.url | relative_url }}">11. {{ s.title }}</a>{% if s.stub %} <span class="rov-meta">outline</span>{% endif %}</td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot"></td><td class="dot">●</td><td class="dot">●</td></tr>
</tbody></table>

Numbers 1 to 10 in the header match the list above. Competencies that no session reaches twice are the thin spots.
