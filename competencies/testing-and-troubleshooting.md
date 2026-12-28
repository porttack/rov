---
layout: competency
title: "6. Testing and troubleshooting"
permalink: /competencies/testing-and-troubleshooting/
source: original
draft: true
competency: 6
---
<!-- DRAFT NOTES, delete before publishing.
All of this wording is Claude's and Eric has not reviewed it. The checks are quoted from the checklist: change both together.
The 2027 box was paraphrased from the 2027 SCOUT and RANGER Manuals, read 2026-12-27. It is in _includes/season-2027/competency-6.md.
Not checked: the outside links and videos were not watched. The leak and towel steps are general practice, not taken from a source: try them on your own housings.
The voltage test description holds only for a simple circuit with one path.
Not written here: a picture or diagram for any section. -->

{% include competency-nav.html %}

Something will stop working, maybe on the pool deck. People who fix things fast are not guessing faster. They know what should happen, and they check one thing at a time.

**Start here:** [Workbook 6: Testing and troubleshooting]({{ '/competencies/testing-and-troubleshooting/workbook/' | relative_url }}). This page has ideas to help you fill it in.

<div class="callout warning" markdown="1">
**Safety.** Unplug before you touch a wire. Use the continuity setting only with the power off. A mentor watches any test with the power on. Never make a short circuit to test something, and never pump air into a sealed housing to look for leaks. Dry hands, and the supply back from the edge.
</div>

<details open markdown="1" id="skills-today">
<summary><strong>What a mentor will watch you do</strong></summary>

● is for every Scout. ○ is going further.

- ● Say what should happen before I test
- ● Change one thing at a time
- ○ Find a planted electrical fault with the meter
- ○ Find a leak or loose joint before it goes in the water
- ○ Write down what failed, what I tried and what happened

</details>

## Say it first

Finish this sentence before you test: "When I ___, ___ should happen, because ___." If you cannot finish it, look at the diagram first. A surprise teaches you something only if you said what you expected.

## One change

If you change three things at once you might fix it and learn nothing. Keep everything else the same, try several times and count. If a change did not help, put it back.

## Find it, do not guess it

Ask four questions: What should happen? What happens? What still works? What changed last?

- What still works rules things out. If all the motors stop, suspect something they share. If one motor stops, suspect something only it uses.
- Look and tug before you measure.
- Then test near the middle of the path to rule out half of it.
- After a fix, run the same test again. If a fuse blew, find out why first.

## Find a break with the meter

- **Power off:** use continuity on one piece at a time. No beep means no path.
- **Power on,** on a practice circuit from a battery pack, with a mentor there: put the black probe on battery negative and move the red probe along the path. In a simple circuit with one path, you read the battery voltage before the break and about zero after it.
- Never use the amps setting. [Competency 3]({{ '/competencies/electrical-and-wiring/' | relative_url }}) says why.

## Leaks and loose joints

1. Dry: look for copper, gaps and cracks. Tug every joint and connector. Lift gently by the tether.
2. Put a dry paper towel inside a housing and close it.
3. With the power off, lower it in and watch. A few bubbles that stop are trapped air. A steady stream from one spot means water is getting in.
4. Lift it out, dry the outside, open it and look at the towel.
5. Only then turn the power on.

Never power anything that got wet inside.

## Write it down

Write the date, what should happen, what did happen, your guess, your test, the result, the one change and what is next. Write down what did not work too, so nobody tries it twice.

## Watch and read

| What | About |
|---|---|
| [Troubleshooting slides, trimmed]({{ '/scout-curriculum/angelfish-troubleshooting-pictures/' | relative_url }}?slides=1,4-8,10-18,2) ([MATE's original](https://docs.google.com/presentation/d/e/2PACX-1vTqmRzMcibVbk7c2fuwQFP7KXkfP8fc69AoR6ZLEIQu3HubhruIKn_XGyrjcQNOVqNQcZ_7uDl5gsJ2/pub?start=false&loop=false&delayms=3000), [notes]({{ '/rovmate/decks/troubleshooting/' | relative_url }})) | Four steps and three faults. Some slides are left out. |
| [MATE's Tracing Voltage through the AngelFish ROV](https://docs.google.com/presentation/d/e/2PACX-1vSh6ZvZqiBwSFxakRX8xcAEMhnHJlqfrmDLYztcvP94ZT4adHUYwgkqycv0LsUaVdbqfLYQSk_DmmxJ/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/tracing-voltage/' | relative_url }})) | A long deck. The first part is one simple circuit. |
| [Testing voltage in a simple circuit](https://vimeo.com/434126629/397cb0c747) | Video |
| [Testing a DPDT switch](https://vimeo.com/434128340/0d80151bfc) | Video |

## Do it

- [Workbook 6: Testing and troubleshooting]({{ '/competencies/testing-and-troubleshooting/workbook/' | relative_url }}), to do outside class
- The fault log on the [session 6 sheet]({{ '/scout-curriculum/session-6-sheet/' | relative_url }})
- We work on this in [session 6]({{ '/scout-curriculum/session-6/' | relative_url }}).

## Go further

- With a mentor, plant a safe fault for a teammate to find, such as something unplugged. Never a short.
- Ask someone who repairs things about their hardest fault.
- Make a quick fix with only what is on the table, then say what you would do properly later.
- Teach someone the four questions, using Explain, Demonstrate, Guide, Enable.

<details open markdown="1" id="this-season-2027">
<summary><strong>This season: 2027</strong></summary>

{% include season-2027/competency-6.md %}

</details>
