---
layout: page
title: "ROV library"
permalink: /rovmate/library/
---



**Reference:** MATE's [AngelFish ROV Guide](https://materovcompetition.org/rov-kits/angelfish-rov-guide). Everything below is from it, in the guide's order. The slide decks, documents and PDFs are MATE's and SeaMATE's, not ours: the first link on each is always the original. After each deck's slide count is a link to its transcript, the slide text as an outline you can read through before using the slides. The times are the guide's own for each part, not for each deck.

{% for sec in site.data.rovmate_library.sections %}
{% assign items = site.data.rovmate_library.items | where: "section", sec.id %}
{% if items.size > 0 %}
{% if sec.title contains "Standards" %}<details class="rov-fold"><summary><strong>{{ sec.title }}</strong></summary>{% else %}## {{ sec.title }}{% endif %}
{% if sec.guide_time != "" %}<p class="legend-note">The guide allows {{ sec.guide_time }}.</p>{% endif %}
<ul class="rov-items">
{% for it in items %}
  <li class="rov-item rov-{{ it.kind }}">
    <span class="rov-kind">{% if it.kind == "deck" %}Slides{% elsif it.kind == "doc" %}Document{% else %}PDF{% endif %}</span>
    {% if it.kind == "deck" and it.page %}<a href="{{ it.source_url }}">{{ it.title }}</a> <span class="rov-meta">{{ it.slides }} slides</span> <a class="rov-out" href="{{ it.page | relative_url }}">transcript</a>
    {% elsif it.kind == "deck" and it.source_url and it.source_url != "" %}<a href="{{ it.source_url }}">{{ it.title }}</a>
    {% elsif it.kind == "deck" %}{{ it.title }} <span class="rov-meta">the link no longer works</span>
    {% elsif it.source_url and it.source_url != "" %}<a href="{{ it.source_url }}">{{ it.title }}</a>
    {% else %}{{ it.title }}{% endif %}
    {% assign vids = site.data.rovmate_videos[it.id] %}{% for v in vids %}<br><span class="rov-kind">Video</span> <a href="{{ v.url }}">{{ v.title }}</a> <span class="rov-meta">{{ v.minutes }} minutes</span>{% endfor %}
  </li>
{% endfor %}
</ul>
{% if sec.title contains "Standards" %}</details>{% endif %}
{% endif %}
{% endfor %}
