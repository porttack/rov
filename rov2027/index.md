---
layout: page
title: "ROV 2027: This Year's Competition"
permalink: /rov2027/
---

Lessons tied to the 2027 MATE ROV competition, **25 Years of Engineering for the Win: From the Deep Sea to Outer Space**. They are grouped by the competition's three tasks. A small <sup style="font-size:0.7em;color:#8a929c;font-weight:600;">R</sup> after a title means the lesson is for Ranger only, and a small <sup style="font-size:0.7em;color:#8a929c;font-weight:600;">S</sup> means Scout only. A lesson with no mark is for both. Printable sheets come with the lessons that need them.

<div class="sim-pair">
  <figure>
    <a href="https://rovsim.porttack.com/app/?mission=scout2027beta&labels=on"><img src="{{ '/assets/img/rov2027/sim-scout.jpg' | relative_url }}" alt="A white PVC frame ROV in a pool with colored squares, a fish and a crab on the floor"></a>
    <figcaption>Scout: try the 2027 pool in the simulator.</figcaption>
  </figure>
  <figure>
    <a href="https://rovsim.porttack.com/app/?mission=ranger2027beta&labels=on"><img src="{{ '/assets/img/rov2027/sim-ranger.jpg' | relative_url }}" alt="A six thruster ROV in a deep pool with task props on the floor"></a>
    <figcaption>Ranger: a deeper pool and six thrusters.</figcaption>
  </figure>
</div>
<p class="rov-sub">Pictures from the <a href="https://rovsim.porttack.com/">ROV Pool simulator</a>, a practice pool you can drive in your browser. The props and the pool layout are our best guess at the 2027 tasks.</p>

{% assign lessons = site.rov2027 | where_exp: "l", "l.companion != true" | sort: "order" %}

<h2 id="task-1">Task 1: Zone Defense: Protecting the Pacific</h2>
{% assign group = lessons | where: "task", 1 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
{% assign prev = "~" %}{% assign has_sub = group | where_exp: "x", "x.subtask" | size %}
{% for l in group %}
{% if has_sub > 0 %}{% assign cur = l.subtask | default: "The whole task" %}{% else %}{% assign cur = "" %}{% endif %}
{% if forloop.first or cur != prev %}{% unless forloop.first %}</ol>{% endunless %}{% if has_sub > 0 %}<h3 class="rov-sub-h">{{ cur }}</h3>{% endif %}<ol class="rov-sessions">{% assign prev = cur %}{% endif %}
  <li><span class="rov-num" aria-hidden="true">{{ l.code | default: l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="{{ l.slides_label | default: 'Slides' }}: {{ l.title }}">&#9654; {{ l.slides_label | default: "Slides" }}</a>{% endif %}{% if l.slides_ranger %} <a class="lesson-companion-link" href="{{ l.slides_ranger | relative_url }}" aria-label="{{ l.slides_ranger_label | default: 'Ranger slides' }}: {{ l.title }}">&#9654; {{ l.slides_ranger_label | default: "Ranger slides" }}</a>{% endif %}{% if l.classes contains 'ranger' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Ranger only.">R</sup>{% elsif l.classes contains 'scout' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Scout only.">S</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span>{% if l.extra_links %}{% assign ws = l.extra_links | where_exp: "x", "x.url contains 'worksheet'" %}{% assign og = l.extra_links | where_exp: "x", "x.url contains 'organizer'" %}{% assign prints = ws | concat: og %}{% if prints.size > 0 %}<br><span class="rov-sub">Printable: {% for x in prints %}<a href="{{ x.url | relative_url }}">{{ x.label | split: ' (' | first }}</a>{% unless forloop.last %} &middot; {% endunless %}{% endfor %}</span>{% endif %}{% endif %}</li>
{% endfor %}
</ol>

<h2 id="task-2">Task 2: Zero-G Training Camp: From Sea to Space</h2>
{% assign group = lessons | where: "task", 2 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
{% assign prev = "~" %}{% assign has_sub = group | where_exp: "x", "x.subtask" | size %}
{% for l in group %}
{% if has_sub > 0 %}{% assign cur = l.subtask | default: "The whole task" %}{% else %}{% assign cur = "" %}{% endif %}
{% if forloop.first or cur != prev %}{% unless forloop.first %}</ol>{% endunless %}{% if has_sub > 0 %}<h3 class="rov-sub-h">{{ cur }}</h3>{% endif %}<ol class="rov-sessions">{% assign prev = cur %}{% endif %}
  <li><span class="rov-num" aria-hidden="true">{{ l.code | default: l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="{{ l.slides_label | default: 'Slides' }}: {{ l.title }}">&#9654; {{ l.slides_label | default: "Slides" }}</a>{% endif %}{% if l.slides_ranger %} <a class="lesson-companion-link" href="{{ l.slides_ranger | relative_url }}" aria-label="{{ l.slides_ranger_label | default: 'Ranger slides' }}: {{ l.title }}">&#9654; {{ l.slides_ranger_label | default: "Ranger slides" }}</a>{% endif %}{% if l.classes contains 'ranger' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Ranger only.">R</sup>{% elsif l.classes contains 'scout' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Scout only.">S</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span>{% if l.extra_links %}{% assign ws = l.extra_links | where_exp: "x", "x.url contains 'worksheet'" %}{% assign og = l.extra_links | where_exp: "x", "x.url contains 'organizer'" %}{% assign prints = ws | concat: og %}{% if prints.size > 0 %}<br><span class="rov-sub">Printable: {% for x in prints %}<a href="{{ x.url | relative_url }}">{{ x.label | split: ' (' | first }}</a>{% unless forloop.last %} &middot; {% endunless %}{% endfor %}</span>{% endif %}{% endif %}</li>
{% endfor %}
</ol>

<h2 id="task-3">Task 3: The Vertical Game: MATE Floats!</h2>
{% assign group = lessons | where: "task", 3 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
{% assign prev = "~" %}{% assign has_sub = group | where_exp: "x", "x.subtask" | size %}
{% for l in group %}
{% if has_sub > 0 %}{% assign cur = l.subtask | default: "The whole task" %}{% else %}{% assign cur = "" %}{% endif %}
{% if forloop.first or cur != prev %}{% unless forloop.first %}</ol>{% endunless %}{% if has_sub > 0 %}<h3 class="rov-sub-h">{{ cur }}</h3>{% endif %}<ol class="rov-sessions">{% assign prev = cur %}{% endif %}
  <li><span class="rov-num" aria-hidden="true">{{ l.code | default: l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="{{ l.slides_label | default: 'Slides' }}: {{ l.title }}">&#9654; {{ l.slides_label | default: "Slides" }}</a>{% endif %}{% if l.slides_ranger %} <a class="lesson-companion-link" href="{{ l.slides_ranger | relative_url }}" aria-label="{{ l.slides_ranger_label | default: 'Ranger slides' }}: {{ l.title }}">&#9654; {{ l.slides_ranger_label | default: "Ranger slides" }}</a>{% endif %}{% if l.classes contains 'ranger' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Ranger only.">R</sup>{% elsif l.classes contains 'scout' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Scout only.">S</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span>{% if l.extra_links %}{% assign ws = l.extra_links | where_exp: "x", "x.url contains 'worksheet'" %}{% assign og = l.extra_links | where_exp: "x", "x.url contains 'organizer'" %}{% assign prints = ws | concat: og %}{% if prints.size > 0 %}<br><span class="rov-sub">Printable: {% for x in prints %}<a href="{{ x.url | relative_url }}">{{ x.label | split: ' (' | first }}</a>{% unless forloop.last %} &middot; {% endunless %}{% endfor %}</span>{% endif %}{% endif %}</li>
{% endfor %}
</ol>

<h2 id="after">After the tasks: the whole score, documents, build and safety</h2>
{% assign group = lessons | where: "task", 4 %}
{% if group.size == 0 %}<p class="rov-sub">Nothing here yet.</p>{% endif %}
{% assign prev = "~" %}{% assign has_sub = group | where_exp: "x", "x.subtask" | size %}
{% for l in group %}
{% if has_sub > 0 %}{% assign cur = l.subtask | default: "The whole task" %}{% else %}{% assign cur = "" %}{% endif %}
{% if forloop.first or cur != prev %}{% unless forloop.first %}</ol>{% endunless %}{% if has_sub > 0 %}<h3 class="rov-sub-h">{{ cur }}</h3>{% endif %}<ol class="rov-sessions">{% assign prev = cur %}{% endif %}
  <li><span class="rov-num" aria-hidden="true">{{ l.code | default: l.order }}</span><a href="{{ l.url | relative_url }}">{{ l.title }}</a>{% if l.slides %} <a class="lesson-companion-link" href="{{ l.slides | relative_url }}" aria-label="{{ l.slides_label | default: 'Slides' }}: {{ l.title }}">&#9654; {{ l.slides_label | default: "Slides" }}</a>{% endif %}{% if l.slides_ranger %} <a class="lesson-companion-link" href="{{ l.slides_ranger | relative_url }}" aria-label="{{ l.slides_ranger_label | default: 'Ranger slides' }}: {{ l.title }}">&#9654; {{ l.slides_ranger_label | default: "Ranger slides" }}</a>{% endif %}{% if l.classes contains 'ranger' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Ranger only.">R</sup>{% elsif l.classes contains 'scout' and l.classes.size == 1 %}<sup class="rsup" style="font-size:0.7em;color:#8a929c;font-weight:600;" title="For Scout only.">S</sup>{% endif %}<br><span class="rov-sub">{{ l.subtitle }}</span>{% if l.extra_links %}{% assign ws = l.extra_links | where_exp: "x", "x.url contains 'worksheet'" %}{% assign og = l.extra_links | where_exp: "x", "x.url contains 'organizer'" %}{% assign prints = ws | concat: og %}{% if prints.size > 0 %}<br><span class="rov-sub">Printable: {% for x in prints %}<a href="{{ x.url | relative_url }}">{{ x.label | split: ' (' | first }}</a>{% unless forloop.last %} &middot; {% endunless %}{% endfor %}</span>{% endif %}{% endif %}</li>
{% endfor %}
</ol>

