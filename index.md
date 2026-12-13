---
layout: home
title: ROV
---

Material for running an ROV program that is the same from one MATE competition
year to the next. This site is being filled in.

## Lessons

{% assign lessons = site.lessons | where_exp: "l", "l.companion != true" | sort: "order" %}
<ol class="rov-sessions">
{% for l in lessons %}
  <li><span class="rov-num" aria-hidden="true">{{ l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides_link %} <span class="rov-meta"><a href="{{ l.slides_link | relative_url }}">slides</a></span>{% endif %}{% if l.organizer_link %} <span class="rov-meta"><a href="{{ l.organizer_link | relative_url }}">organizer</a></span>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span></li>
{% endfor %}
</ol>

## ROV 2027: this year's competition

[Lessons by task](/rov2027/) for the 2027 competition, with slides and printable worksheets, the [Hurricane Map Tool](/rov2027/maptool/) and [Hurricane Path Practice](/rov2027/hurricane-practice/). Next year's competition gets its own section and this one stays as an archive.

[RANGER 2027 Manual Navigator](/ranger2027/): a study aid for the 2027 Ranger manual, by topic, in our own words with page citations. It never shows the manual's text.

## ROV Scout Journey

[Eleven sessions for a first MATE ROV team](/rovmate/): build an AngelFish ROV from SeaMATE's kit, test it in the pool, then add a float, props, company roles and a final presentation. The teacher's plan, with [the library of MATE's slide decks](/rovmate/library/) and [what to order](/rovmate/materials/).

## ROV Robotics (archive)

[The studio program](/rovrobotics/): sprints, pool days, design decision records and 40 lesson cards on water physics, electricity, control, software and ocean science. It went unused and most of it is a rough draft, so it is kept here as an archive.

## For the teacher

[Everything we have for ROV](/resources/): an inventory of every ROV resource across these sites, by what a team has to do, with how finished each piece is.

## Elsewhere

- [SLV ROV: calendar, newsletter and year view](https://slvrov.porttack.com/)
- [Learn: computer science and robotics pathways, and the standards alignment](https://learn.porttack.com/)
