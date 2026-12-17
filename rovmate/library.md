---
layout: page
title: "ROV library"
permalink: /rovmate/library/
---

<p class="rov-back"><a href="{{ '/rovmate/' | relative_url }}">&larr; ROV Scout Journey</a></p>


Everything in SeaMATE's AngelFish General Guide, in the guide's order. A slide deck links to a page here with its text, and to the original on Google; a document or PDF links to the original. The times are the guide's own for each part, not for each deck.

**Where these fit.** The [ROV Scout Journey](/rovmate/) uses most of this in eleven sessions, and the [materials list](/rovmate/materials/) says what to buy. SeaMATE sells the [AngelFish kit and teaching materials](https://seamate.org/collections/angelfish-rovs) this guide was written for. The 2027 [Scout and Ranger lessons](/2027/scoutlessons/) are separate: they cover the competition tasks, not the build.

{% for sec in site.data.rovmate_library.sections %}
{% assign items = site.data.rovmate_library.items | where: "section", sec.id %}
{% if items.size > 0 %}
{% if sec.title contains "Standards" %}<details class="rov-fold"><summary><strong>{{ sec.title }}</strong></summary>{% else %}## {{ sec.title }}{% endif %}
{% if sec.guide_time != "" %}<p class="legend-note">The guide allows {{ sec.guide_time }}.</p>{% endif %}
<ul class="rov-items">
{% for it in items %}
  <li class="rov-item rov-{{ it.kind }}">
    <span class="rov-kind">{% if it.kind == "deck" %}Slides{% elsif it.kind == "doc" %}Document{% else %}PDF{% endif %}</span>
    {% if it.kind == "deck" and it.page %}<a href="{{ it.page | relative_url }}">{{ it.title }}</a> <span class="rov-meta">{{ it.slides }} slides</span> <a class="rov-out" href="{{ it.source_url }}">original on Google</a>
    {% elsif it.kind == "deck" %}{{ it.title }} <span class="rov-meta">the link no longer works</span>
    {% elsif it.source_url and it.source_url != "" %}<a href="{{ it.source_url }}">{{ it.title }}</a>
    {% else %}{{ it.title }}{% endif %}
  </li>
{% endfor %}
</ul>
{% if sec.title contains "Standards" %}</details>{% endif %}
{% endif %}
{% endfor %}
