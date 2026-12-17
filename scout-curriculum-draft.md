---
layout: page
title: "Scout curriculum: first draft"
permalink: /scout-curriculum/draft/
---
<!-- DRAFT NOTES, delete before publishing.
Eric's words: none yet. Eric said the ROV Scout Journey was his first whack at the Scout ROV Curriculum.
Claude's words: the competency names and the session-by-session assignments below are all Claude's first guesses, made from each session's title, subtitle and clock. Nothing was checked against the session pages' "Students leave with" lists.
Sessions 5 to 11 are outlines in the Journey, so their rows are guesses about what they will become.
To do: Eric keeps, cuts and renames competencies; decide how many a Scout should reach; decide what "reaching" one means (a check-off? a build? a talk?). Not linked from the menu or home page. -->

*Draft, not linked from anywhere. A first guess at the core competencies, laid over the [ROV Scout Journey](/rovmate/). A dot means the session teaches it. Change any of it.*

## The competencies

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

## The Journey, session by session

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
