---
layout: competency
title: "3. Electrical and wiring"
permalink: /competencies/electrical-and-wiring/
source: original
draft: true
competency: 3
---
<!-- DRAFT NOTES, delete before publishing.
All of this wording is Claude's and Eric has not reviewed it. The checks are quoted from the checklist: change both together.
The 2027 box was paraphrased from the 2027 SCOUT Manual, pp. 38 to 40, and the RANGER Manual, pp. 70 to 85, read 2026-12-27. It is in _includes/season-2027/competency-3.md.
Not checked: the outside links and videos were not watched. The crimping, sealing and meter steps are general practice, not taken from a source: try them with your own tools.
Not written here: a picture or diagram for any section. -->

{% include competency-nav.html %}

Power has to get from the supply to your motors safely. This page covers how to measure it, protect it and connect it.

**Start here:** [Workbook 3: Electrical and wiring]({{ '/competencies/electrical-and-wiring/workbook/' | relative_url }}). This page has what you need to fill it in.

<div class="callout warning" markdown="1">
**Safety.** Never put a meter or a wire in a wall outlet. Never join red to black. Practice on battery packs. Do not plug anything into the 12 V supply until a mentor has checked it. Water and power stay apart.
</div>

<details open markdown="1" id="skills-today">
<summary><strong>What a mentor will watch you do</strong></summary>

● is for every Scout. ○ is going further.

- ● Set the meter and read the supply voltage
- ● Check with the meter whether a wire is connected end to end
- ● Say what the fuse protects, and find it
- ● Strip a wire without cutting the strands
- ○ Crimp a Powerpole that survives a tug
- ○ Seal a joint with solder-shrink, with no copper showing
- ○ Trace power from the supply to one motor on the SID

</details>

## Circuits

A **circuit** is a loop. Electricity leaves one side of the supply, goes through your parts and comes back to the other side.

- **Voltage** is the push. It is measured in volts (V).
- **Current** is how much is flowing. It is measured in amps (A).
- A **closed** circuit is a complete loop, so current flows. An **open** circuit has a gap, so it does not. A switch makes a gap on purpose.
- A **short circuit** is a path from one side of the supply to the other with nothing useful in the way. The current gets very large and wires get hot.
- **Ground** is the side everything returns to. On your robot that is the negative (black) wire.

Try it in [PhET Circuit Construction Kit](https://phet.colorado.edu/sims/html/circuit-construction-kit-dc/latest/circuit-construction-kit-dc_all.html){:target="_blank" rel="noopener"}, where nothing can get hot.

## The meter

A multimeter measures several things. The dial picks which one, so look at the dial every time before you touch a wire.

**To read a supply or battery voltage**

1. Black lead in the COM socket, red lead in the socket marked V.
2. Turn the dial to DC volts, the V with straight lines.
3. Red probe on positive, black probe on negative. Do not let the probes touch each other.

**To check a wire, switch or fuse (continuity)**

1. Turn the power off and unplug.
2. Turn the dial to continuity and touch the probes together. The meter should beep.
3. Put one probe on each end of the thing you are testing. A beep means there is a path.

Leave the amps settings alone. On amps the meter acts like a plain wire, so putting it across a battery or supply makes a short circuit.

## The fuse

A fuse is a part that is meant to break. When too much current flows, the metal inside melts and opens the circuit. It protects your wires and parts from overheating.

- The number on it is how many amps it is made to carry.
- It goes close to where power comes in, so that almost all of your wiring is behind it.
- To judge a size, add up the current of everything that could run at once. For example, two motors at 2 A each draw 4 A together.
- If a fuse blows, find out why before you put in another one. Never use a bigger fuse to make the problem go away.

## Stripping and crimping

**Stripping** takes the plastic off the end of a wire and leaves the copper whole.

1. Match the hole on the stripper to the wire size.
2. Take off only as much as the connector needs.
3. Look closely. If strands are cut or missing, cut the end off and do it again.

**Crimping** squeezes a metal contact onto the copper.

1. Slide the stripped end fully into the barrel, with no loose strands outside it.
2. Use the crimping tool, not pliers. A ratcheting one will not let go until the squeeze is finished.
3. Push the contact into its plastic housing until it clicks.
4. Tug it. If it comes off, it was going to come off in the pool.

Videos: [manual wire stripper](https://vimeo.com/861799434){:target="_blank" rel="noopener"} and [ratcheting crimper](https://vimeo.com/862611651){:target="_blank" rel="noopener"}.

## Sealing a joint

A solder-seal connector is a clear sleeve with a ring of solder in the middle and a ring of glue at each end. Heat melts all three.

1. Slide the sleeve onto one wire **before** you join them.
2. Twist the two stripped ends together.
3. Center the solder ring over the twist.
4. Heat evenly until the solder soaks into the strands and the glue closes both ends. Do not touch it while it is hot.
5. Let it cool, then look for bare copper and tug it.

Water creeps in wherever it can, so a joint that only looks covered is not sealed. Videos: [solder and seal connectors](https://vimeo.com/432665477/5303c66233){:target="_blank" rel="noopener"}. Use the heat gun only with an adult there.

## The system diagram

A system integration diagram, or **SID**, is a map of your wiring. Lines are wires and symbols are parts. To trace power to a motor, start at the supply, follow the line through each part to the motor, then follow the return line back. If you cannot follow it on paper, it will be hard to fix on the pool deck.

## Watch and read

| What | About |
|---|---|
| [Multimeter slides, trimmed]({{ '/scout-curriculum/angelfish-multimeter-pictures/' | relative_url }}?slides=1,3,4,5,6,9,10,11,12,13,16,2) ([MATE's original](https://docs.google.com/presentation/d/e/2PACX-1vQQmtfJgr958EwnIs4mHeInAdVA22NVUOaB35r6g2CjVZj4CBzTqzZXC9VqRRcdzcj1fs4ZxRsc_V79/pub?start=false&loop=false&delayms=3000)) | Volts and ohms. Left out: lead storage, standing the meter, amps and a repeated warning. |
| [SparkFun: how to use a multimeter](https://learn.sparkfun.com/tutorials/how-to-use-a-multimeter) | A longer guide with photos |
| [System diagram slides, trimmed]({{ '/scout-curriculum/angelfish-sid-pictures/' | relative_url }}?slides=1,3-10,2) ([MATE's original](https://docs.google.com/presentation/d/e/2PACX-1vSdOTp_vwrL4_MWoJAcH-Ie3tAfcRIGo64UoMPmeB01K1r1oFjVR20UaeuqBqRxvtBp9BcmQkprV6j6/pub?start=false&loop=false&delayms=3000), [notes]({{ '/rovmate/decks/sid/' | relative_url }})) | How the AngelFish diagram is read. Left out: the last slide, a very complex diagram. |
| [MATE's Solder and Seal Connectors](https://docs.google.com/presentation/d/e/2PACX-1vT4JMYEs6BxoZwfbCDAJCnSBD6G3ZFfsCbNVuL8fExFop4qkAp_8xt75x9i71hdBKoJ4IcbrqN8HmmF/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/solder-seal/' | relative_url }})) | Slides on sealing a joint |
| [MATE's Creating your ROV's power wire](https://docs.google.com/presentation/d/e/2PACX-1vTaiR7vCWQm75GpbvBVTWCD07zWBAyMjzrIbJ2ZU5jcQbSgvGl4wNHJI6djzyW-TKSkbu0Wxaf5uSIo/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/power-wire/' | relative_url }})) | Slides on the whole power wire |

## Do it

- [Workbook 3: Electrical and wiring]({{ '/competencies/electrical-and-wiring/workbook/' | relative_url }}), to do outside class
- We work on this in [session 2]({{ '/scout-curriculum/session-2/' | relative_url }}), [session 3]({{ '/scout-curriculum/session-3/' | relative_url }}) and [session 5]({{ '/scout-curriculum/session-5/' | relative_url }}).

## Go further

- Measure a battery pack before and after running a motor. What changed?
- Draw the diagram of something simple at home, such as a flashlight, without opening it. Ask an adult whether you got it right.
- Read about wire gauge, and find out why long thin wires matter on a tether.
- Teach someone to check a wire with the meter, using Explain, Demonstrate, Guide, Enable.

<details open markdown="1" id="this-season-2027">
<summary><strong>This season: 2027</strong></summary>

{% include season-2027/competency-3.md %}

</details>
