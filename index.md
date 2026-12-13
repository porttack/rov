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

## Elsewhere

- [SLV ROV: calendar, newsletter and year view](https://slvrov.porttack.com/)
- [Learn: computer science and robotics pathways, and the standards alignment](https://learn.porttack.com/)
