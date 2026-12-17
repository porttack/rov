---
layout: page
title: "ROS 2"
permalink: /ros2/
---
<!--
DRAFT NOTES, delete before publishing.
- Written by Claude on 2026-12-17. docs.ros.org refuses automated requests (a bot check), so none of these ROS pages was opened. The Releases, documentation index and Lyrical index addresses came from a web search; the Installation, Tutorials and Concepts addresses follow the site's usual pattern and still need one click each. The micro-ROS repository address also came from the search.
- Which release to point students at is Eric's call. Search results say Jazzy is supported to May 2029 and Lyrical (May 2026) is the newest; Kilted's status was unclear. The links below use jazzy; swap the word in the address for another release.
- The DigiKey playlist was added at Eric's request (2026-12-17). I confirmed only its title and channel. I have not watched it, and I do not know which ROS release it uses; the ROS commands change between releases, so check that against the release chosen above.
- Not checked: which of these the students would use (ROS 2 is a Pico-to-ROS 2 step in the older roadmap notes, not a Scout topic), and whether the district's computers can run it.
-->
**Reference:** [ROS 2](https://docs.ros.org/) (the Robot Operating System) is the free software that many research and industry robots use to pass messages between programs. These are the project's own pages.

## Start here
- [Distributions](https://docs.ros.org/en/jazzy/Releases.html). The list of ROS 2 releases and how long each is supported. Pick one before you install anything.
- [ROS 2 documentation (Jazzy)](https://docs.ros.org/en/jazzy/index.html)
- [ROS 2 documentation (Lyrical, the newest as of May 2026)](https://docs.ros.org/en/lyrical/index.html)

## Learn it
- [Installation](https://docs.ros.org/en/jazzy/Installation.html)
- [Tutorials](https://docs.ros.org/en/jazzy/Tutorials.html). Start with the beginner tutorials: nodes, topics, services, then writing a publisher and subscriber.
- [Concepts](https://docs.ros.org/en/jazzy/Concepts.html). The ideas behind nodes, topics, services and actions.

## A video series
- [Introduction to ROS](https://www.youtube.com/playlist?list=PLEBQazB0HUySWueUF2zNyrA8LSX3rDvE7) (DigiKey, on YouTube). A playlist of tutorial videos. It is not from the ROS project.

## From a Pico
- [micro-ROS on the Raspberry Pi Pico](https://github.com/micro-ROS/micro_ros_raspberrypi_pico_sdk). The project's Pico (RP2040) integration. Its own notes say it is not ready for production use. It runs C, not MicroPython, and talks to a ROS 2 computer through an agent program.
- [Getting started with micro-ROS on the Raspberry Pi Pico](https://ubuntu.com/blog/getting-started-with-micro-ros-on-raspberry-pi-pico) (Ubuntu). A walk-through, not from the ROS project. Check its ROS release against the one you chose.
