---
layout: page
title: "DFRobot"
permalink: /dfrobot/
---
<!--
DRAFT NOTES, delete before publishing.
- Written by Claude on 2026-12-17. Every link loaded that day and the titles are DFRobot's own. I did not open the pages in full; the notes under each link come from search summaries of them, so check them against the page before students rely on them (the waterproofing note on the turbidity sensor matters most).
- I picked the three sensors because they match the Cloudy Water Lab and the float lab (turbidity, temperature, conductivity). Eric knows what the kids actually use from DFRobot; this list is a guess. Nothing from DFRobot's servo, motor or Pico products yet.
- An early search result claimed SEN0710 was a turbidity sensor. Its page says it is a water conductivity sensor, so it is listed as that.
-->
**Reference:** [DFRobot](https://www.dfrobot.com/) sells sensors and boards for Arduino, Raspberry Pi and other small computers. Its [product wiki](https://wiki.dfrobot.com/) has the manuals, wiring and example code for each part. These are their own pages.

## Turbidity
- [Gravity: Analog Turbidity Sensor for Arduino (SEN0189)](https://wiki.dfrobot.com/sen0189/). It shines light through the water and measures how much gets through. The wiki says the top of the probe is not waterproof, so only the tip goes in the water.
- [Reference](https://wiki.dfrobot.com/sen0189/docs/17999) and [analog output code for Arduino](https://wiki.dfrobot.com/sen0189/docs/18001)
- [Turbidity Sensor FAQ](https://www.dfrobot.com/forum/topic/315216) (DFRobot forum)

## Temperature
- [Waterproof DS18B20 Sensor (DFR0198)](https://wiki.dfrobot.com/dfr0198/). Rated IP68. The bare probe needs a pull-up resistor.
- [Gravity Waterproof DS18B20 Temperature Sensor Kit (KIT0021)](https://wiki.dfrobot.com/kit0021/). The same probe with an adapter that has the pull-up built in, so it plugs in without soldering.

## Conductivity and salinity
- [RS485 Water Conductivity Sensor K=10 (SEN0710)](https://wiki.dfrobot.com/sen0710/). The page title lists EC, TDS and salinity.
