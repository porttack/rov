---
layout: page
title: "Blue Robotics guides"
permalink: /bluerobotics/
---
<!--
DRAFT NOTES, delete before publishing.
- Claude chose which guides to list from Blue Robotics' full list at bluerobotics.com/learn/ (about 120), grouped by the parts students keep using. Eric decides what stays, what is missing and the order.
- Titles are theirs. Every link was in that list on 2026-12-17; none was opened and read through. The one sentence of description (O-rings, under Tubes and enclosures) is from the watertight enclosure and box guides.
- Left out on purpose: buyer's guides and shopping pages (Eric does not want to tell people what to order), BlueBoat, sonar and the other add-ons.
- Not done: Blue Robotics' product documentation at docs.bluerobotics.com and their videos. Not looked at.
-->
**Reference:** [Blue Robotics](https://bluerobotics.com/) makes the tubes, penetrators, thrusters, cameras and depth sensors many teams use. These are their own guides. Everything links to their site, and the pictures and text are theirs. The [full list](https://bluerobotics.com/learn/) has many more.

{% for sec in site.data.bluerobotics.sections %}
## {{ sec.title }}
{% if sec.note %}<p class="legend-note">{{ sec.note }}</p>{% endif %}
<ul class="rov-items">
{% for it in sec.items %}
  <li class="rov-item"><a href="{{ site.data.bluerobotics.base }}{{ it.slug }}/">{{ it.title }}</a></li>
{% endfor %}
</ul>
{% endfor %}
