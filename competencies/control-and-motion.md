---
layout: competency
title: "4. Control and motion"
permalink: /competencies/control-and-motion/
source: original
draft: true
competency: 4
---
<!-- DRAFT NOTES, delete before publishing.
All of this wording is Claude's and Eric has not reviewed it. The checks are quoted from the checklist: change both together.
The 2027 box was paraphrased from the 2027 SCOUT and RANGER Manuals, read 2026-12-27. It is in _includes/season-2027/competency-4.md.
Not checked: the outside links and videos were not watched.
The mentor line: this page explains how parts work. It does not say which to use or how to lay out a robot.
Not written here: a picture or diagram for any section. -->

{% include competency-nav.html %}

Power that gets there safely is competency 3. This one is about making the robot do what you told it to: which way, how fast and which motor.

**Start here:** [Workbook 4: Control and motion]({{ '/competencies/control-and-motion/workbook/' | relative_url }}). This page has what you need to fill it in.

<div class="callout warning" markdown="1">
**Safety.** Hands and hair stay away from propellers before power goes on, and say so out loud. Practice on battery packs. Do not plug anything into the 12 V supply until a mentor has checked it. Unplug before you move a wire.
</div>

<details open markdown="1" id="skills-today">
<summary><strong>What a mentor will watch you do</strong></summary>

● is for every Scout. ○ is going further.

- ● Run a motor both ways and say what changed
- ● Connect a motor controller and check it before powering
- ○ Change motor speed and describe the signal in my own words
- ○ Show which motor moves the robot which way
- ○ Plug a servo in and move it
- ○ Wire a switch that reverses a motor
- ○ Draw an H-circuit and explain how it reverses a motor
- ○ Fix a motor that runs backwards

</details>

## Which way

A small DC motor turns one way when current goes through it in one direction, and the other way when the current is turned around. Swap which wire is positive and the motor reverses.

A switch can do the swapping for you. A **DPDT** switch (double pole, double throw) moves two wires at once between two sets of contacts, so one flip can trade positive and negative at the motor.

## The H-circuit

Picture the letter H. The motor is the bar across the middle. Each of the four half posts has a switch in it. The tops of the posts go to positive and the bottoms go to negative.

- Close the top switch on one side and the bottom switch on the other. Current crosses the motor one way.
- Open those, and close the other pair. Current crosses the other way.
- **Never close both switches on the same side.** That joins positive to negative with nothing in between, which is a short circuit.

Motor controllers usually have an H-circuit inside, with electronic switches instead of ones you flip.

## How fast

A **motor controller** sits between the supply and the motor. A small signal tells it which way and how fast.

Many controllers change speed by switching the power on and off very quickly. This is called **pulse width modulation**, or PWM. The more of each cycle the power is on, the faster the motor turns. Read more in [SparkFun's guide to PWM](https://learn.sparkfun.com/tutorials/pulse-width-modulation){:target="_blank" rel="noopener"}.

Before powering a controller, check which wires are power, which go to the motor and which carry the signal. Its instructions say. A controller wired backwards can be ruined at once.

## Servos

A **servo** is a motor with a position sensor and a small circuit inside. You do not tell it how fast to spin. You tell it where to go, and it goes there and holds. Read its instructions for its voltage, because many servos cannot take 12 V.

## Moving the robot

A spinning propeller pushes water one way, and the water pushes the robot the other way. That push is called **thrust**. What the robot does depends on where each motor is, which way it points and which way it is turning.

To learn yours, run one motor at a time and write down what happens. If a motor does the opposite of what you expected, there is more than one place you could fix it. Find them, then choose.

## Watch and read

| What | About |
|---|---|
| [ROV tutorial 2A: basic circuitry with a DPDT switch](https://vimeo.com/64323120) | The switch |
| [ROV tutorial 2B: running a motor forward or reverse](https://vimeo.com/64335287) | Watch after you have tried |
| [MATE's How Switches Work](https://docs.google.com/presentation/d/e/2PACX-1vS87-iq1PT2Sxg2gHDr5IxD3xLUDWCJ1Pg8SIK3_OgzrH1tBLwpxf69Dx0fFs8KwAvm65sh5IB8q-gi/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/switches/' | relative_url }})) | Slides on the switch |
| [MATE's Connecting the Motors to the Tether](https://docs.google.com/presentation/d/e/2PACX-1vTJMsGfYnWx4QH8q5Sg8o6aLhdxq6IPWusgLCA6ziR-BCOlPEpxhUcy_I1Q0me2z695SPmfjyQyBKzr/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/motors/' | relative_url }})) | Slides on motors |
| [MATE's Attaching Propellers to the Motors](https://docs.google.com/presentation/d/e/2PACX-1vT4Y5R5tdTKjkt-p8Nh4H92TbXgnJ9fwY_43HqT1g4gGURMVNj59lkxz6pV4XoALNTm_cE2GIU4UCr0/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/propellers/' | relative_url }})) | Slides on propellers |

## Do it

- [Workbook 4: Control and motion]({{ '/competencies/control-and-motion/workbook/' | relative_url }}), to do outside class
- We work on this in [session 2]({{ '/scout-curriculum/session-2/' | relative_url }}) and [session 3]({{ '/scout-curriculum/session-3/' | relative_url }}).

## Go further

- Find two things at home that change a motor's speed, and ask an adult how they think each one does it.
- Ask someone who drives something by remote control what makes it easy or hard.
- Draw what you would want your controls to feel like, then ask your pilot the same question.
- Teach someone why both switches on one side of an H-circuit must never close.

<details open markdown="1" id="this-season-2027">
<summary><strong>This season: 2027</strong></summary>

{% include season-2027/competency-4.md %}

</details>
