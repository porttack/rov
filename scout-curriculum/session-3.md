---
layout: page
title: "Scout session 3: motor control and connections"
permalink: /scout-curriculum/session-3/
---
<!-- DRAFT NOTES, delete before publishing.
Eric's words and choices: 4 hour sessions; Scouts will use motor controllers; strain relief and tethers matter; ocean material every class; dig into the manual; duty card, team retro, one minute table talk.
Claude's words: all wording, timing, the bench steps, the seal and pull tests, table talk prompts, answer key and supply list. Not taught.
Checked: rules and pages against the 2027 SCOUT Manual (printed pp. 23-26, 38-42, 47, 59). SeaMATE slides and videos are linked, not copied; videos not watched.
To check: which motor controller (its voltage range, wiring, what it does when the signal is lost); that a meter across the motor leads gives a readable number on it; whether your meters read resistance high enough to show a leak in salt water; try the whole bench once yourself. FLUID-004S (p. 41) against the syringe hydraulics diagram note (p. 59): ask MATE or the regional coordinator.
To do: standards, date. -->

**Learning goals.** Students can connect a motor controller and check it before powering it, run a motor at different speeds in both directions, seal a wet connection and test the seal, and say what strain relief protects.

## Print

- [Student sheet]({{ '/scout-curriculum/session-3-sheet/' | relative_url }}), front and back, one per student
- [Solar panel organizer]({{ '/rov2027/solar-panel-organizer/' | relative_url }}), page 1 today (Parts 1 and 2)
- The duty card and team retro, one per team

## Slides to show

Do not print these.

| When | Deck | Slides |
|---|---|---|
| Ocean opener (working in space) | [Solar Panel Pit Stop]({{ '/rov2027/solar-panel-slides/' | relative_url }}) | 1 to 7 |
| Seal and strain relief | [Solder and Seal](https://docs.google.com/presentation/d/e/2PACX-1vT4JMYEs6BxoZwfbCDAJCnSBD6G3ZFfsCbNVuL8fExFop4qkAp_8xt75x9i71hdBKoJ4IcbrqN8HmmF/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/solder-seal/' | relative_url }})) | As a reminder, if needed |
| Manual | [Task 2 summary, Scout]({{ '/rov2027/task2-summary-scout-slides/' | relative_url }}) | 1 to 8, after the groups have read |

## Order early

| Item | For |
|---|---|
| Motor controllers you have already tried, one per team plus a spare | Bench |
| Whatever drives them (transmitter, knob or board) and its batteries | Bench |
| A clamp or block to hold each motor | Bench |
| Wire offcuts, solder-seal connectors, hot glue, self-vulcanizing tape, silicone | Seal test |
| Tub, water, salt | Seal test |
| A short length of tether cable and a practice box or pipe end | Strain relief |
| Ways to hold a cable to try, including cable glands | Strain relief |

<div class="callout warning" markdown="1">
**Safety.** No power wire goes on the supply until it passed last session's check. Unplug before changing any wiring. Props off, motor clamped, hands and hair clear. Run a motor out of water only in short bursts. Never power anything that is sitting in the salt water tub. One heat gun station and one hot glue station, each with an adult nearby. Glasses on for pulling and cutting.
</div>

## The session

| About | Block | What happens |
|---|---|---|
| 20 min | Setup | Duty card. New student gets the safety talk and a partner. |
| 20 min | Ocean opener | [Solar panel slides]({{ '/rov2027/solar-panel-slides/' | relative_url }}) 1 to 7 with organizer page 1 |
| 20 min | Short lesson | What a motor controller does. Pulses, and what changing their width does. |
| 55 min | Motor bench | Sheet Part 1 |
| 15 min | Break and food | |
| 10 min | Table talk | Three or four students, one minute each, standing. [Page and topics]({{ '/scout-curriculum/table-talk/' | relative_url }}) |
| 45 min | Seal and strain relief | Sheet Parts 2 and 3. Seal first, so the samples soak. |
| 15 min | Claws | Sheet Part 4. Test what they built against Task 2 and the rules. |
| 20 min | Manual | Sheet Part 5 |
| 20 min | Retro and clean up | Read the seal samples. Retro, duty card, checker, parent. |

## Facilitator notes

**Before the bench.** Any team whose power wire did not pass, or who skipped the reversing switch, finishes that first.

**Short lesson.** A switch is all on or all off. A motor controller switches on and off very fast, and the share of time it is on sets the speed. Flicking the room lights shows the idea. If yours takes a hobby servo signal, the pulse width tells it what to do: about 1500 microseconds is stop on most. Check yours.

**Motor bench.** Demonstrate the connections and the check once, then guide. You look at every setup before it is powered. Each student gets a turn on the wiring or the meter, not only on the stick. Fast teams plot volts against stick position on graph paper.

**The rules on the bench.** The supply can read as high as 14.8 V (p. 38, ELEC-002S), so check that the controller can take it. A disconnected system must stop within 5 seconds (p. 40, ELEC-010S): pull the plug and watch. Also switch off the transmitter or unplug the signal and see what the motor does.

**Seal test.** Each pair seals the end of a two wire offcut two different ways, plus one left bare to compare. Sealed ends go in salt water, dry ends stay out. With the meter on resistance, between the two dry ends: no reading means no leak so far, and a number means water is getting across. Silicone and epoxy need longer to cure, so test those next session. A tub does not show what pool depth does.

**Strain relief.** Students try their own idea before any video. The manual says tape, glue, zip ties and other quick methods are not acceptable, and the ROV should survive being lifted by the tether (pp. 41 to 42, ELEC-012S). Cable glands are acceptable. The [SeaMATE video](https://vimeo.com/448328432/f7eab0aeb0) shows one way among several.

**Claws.** The manual says Scouts may not pressurize any system above ambient pressure (p. 41, FLUID-004S). A claw worked by pushing water or air through tubing may not be allowed, although the diagram notes on p. 59 mention syringe hydraulics. Let students read the rule and write the question. Get an answer before a team spends more time on one. Which tool to use is theirs to choose.

**Manual.** One part of Task 2 per group, taught standing: solar panel (pp. 23 to 24), hurricane eye (pp. 24 to 25), cargo payload (p. 25), antenna (pp. 25 to 26).

**Table talk prompts.** You are a motor controller, describe your day. Sell us this leaky connector. What would you miss most on a space station? Explain "slow down" to a thruster.

## Answer key

- Stopped: stick in the middle on most controllers. The meter reads near zero.
- Other direction: the meter shows a minus sign.
- A leak: salt water carries current, so the meter shows a number between wires that should not be connected.
- Strain relief: a pull goes into the frame or box, not into the wires and joints.
- Task 2, Scout: 50 points. Solar panel 20, hurricane eye 10, cargo payload 10, antenna 10.
- Antenna comes out: the points are lost until it is put back.

## Skills open today

Tell students these can be signed today. Pick a few to watch closely.

- Connect a motor controller and check it before powering it
- Run a motor both ways at different speeds, and say what changed
- Fix a motor that runs the wrong way
- Seal a wet connection, and test it
- Show strain relief that survives a pull
- Explain what one part of Task 2 asks

**If you run long**, move the claws to session 4. Keep the bench, the seal test and the clean up.

## AngelFish slides and videos

From MATE's AngelFish kit guide, made by SeaMATE. They are linked, not copied. A slide link opens the original; "notes" is the text we pulled onto this site. Watch a video before you show it.

| AngelFish item | What it is | When |
|---|---|---|
| [Basic Electrical Troubleshooting - AngelFish](https://docs.google.com/presentation/d/e/2PACX-1vTqmRzMcibVbk7c2fuwQFP7KXkfP8fc69AoR6ZLEIQu3HubhruIKn_XGyrjcQNOVqNQcZ_7uDl5gsJ2/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/troubleshooting/' | relative_url }})) | Slides, 19 | Teacher preparation for the bench |
| [Tracing Voltage through the AngelFish ROV](https://docs.google.com/presentation/d/e/2PACX-1vSh6ZvZqiBwSFxakRX8xcAEMhnHJlqfrmDLYztcvP94ZT4adHUYwgkqycv0LsUaVdbqfLYQSk_DmmxJ/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/tracing-voltage/' | relative_url }})) | Slides, 34 | A fast group, or a fault you cannot find |
| [Connecting the Motors to the Tether](https://docs.google.com/presentation/d/e/2PACX-1vTJMsGfYnWx4QH8q5Sg8o6aLhdxq6IPWusgLCA6ziR-BCOlPEpxhUcy_I1Q0me2z695SPmfjyQyBKzr/pub?start=false&loop=false&delayms=3000) ([notes]({{ '/rovmate/decks/motors/' | relative_url }})) | Slides, 11 | Joining motor wires to the tether |
| [Connecting the Tether to the Motors Using Solder & Seal](https://vimeo.com/461893184/42e3287260) | Video, 8 min | Teacher preparation |
| [AngelFish Testing the Wires 1](https://vimeo.com/448325280/a9d8914f08) | Video, 2 min | Seal and strain relief |
| [AngelFish Adding the Strain Relief](https://vimeo.com/448328432/f7eab0aeb0) | Video, 2 min | After students have tried their own |

The AngelFish control box uses switches, so none of it teaches motor controllers. Their pneumatics videos are left out because Scouts may not pressurize a system (p. 41).

## References

### For students

- [Pulse width modulation](https://learn.sparkfun.com/tutorials/pulse-width-modulation) (SparkFun)
- [Hobby servo tutorial](https://learn.sparkfun.com/tutorials/hobby-servo-tutorial) (SparkFun), for the pulses many motor controllers listen for
- [Solder and seal connectors](https://vimeo.com/432665477/5303c66233) (video, 4 minutes)

### For teachers

- [AngelFish ROV guide](https://materovcompetition.org/rov-kits/angelfish-rov-guide) (MATE)
- [2027 SCOUT Manual](https://20693798.fs1.hubspotusercontent-na1.net/hubfs/20693798/2027%20MATE%20ROV%20Competition/Full%20Competition%20Manuals/2027%20SCOUT%20Manual%20Final_w_CoverPage.pdf), pp. 23 to 26 and 38 to 42
