---
layout: page
title: "MediaMTX"
permalink: /mediamtx/
---
<!--
DRAFT NOTES, delete before publishing.
- Written by Claude on 2026-12-17 from the project's README and the titles of its documentation pages. Every link loaded that day. The pages themselves were not read beyond the README.
- Why the students use it (camera video from the ROV to the surface) is my guess from what the software does. Eric should say what it is for in the class, or cut the sentence.
- Not checked: licence (the repository says nothing I looked at), which version we use, and whether it runs on the Pi the way the class sets it up.
-->
**Reference:** [MediaMTX](https://mediamtx.org/) is free software that takes a live video stream in one format and hands it out in others. A camera can send video to it, and a browser, VLC or another program can watch it. It is a single program with nothing else to install, and it runs on Linux, Windows and macOS. These are the project's own pages.

## Start here
- [Introduction](https://mediamtx.org/docs/kickoff/introduction)
- [Install](https://mediamtx.org/docs/kickoff/install)
- [Publish and read streams](https://mediamtx.org/docs/features/publish-and-read). The protocols it speaks (WebRTC, RTSP, RTMP, SRT, HLS and others) and what can send or watch each.

## Getting a camera in
- [Publish with Raspberry Pi Cameras](https://mediamtx.org/docs/publish/raspberry-pi-cameras)
- [Publish with FFmpeg](https://mediamtx.org/docs/publish/ffmpeg)

## Useful features
- [WebRTC-specific features](https://mediamtx.org/docs/features/webrtc-specific-features). WebRTC is how a browser watches a stream with little delay.
- [Record streams](https://mediamtx.org/docs/features/record)
- [Always-available streams](https://mediamtx.org/docs/features/always-available). The stream stays up when the camera is off.
- [Authentication](https://mediamtx.org/docs/features/authentication)

## The code
- [MediaMTX on GitHub](https://github.com/bluenviron/mediamtx) and its [releases](https://github.com/bluenviron/mediamtx/releases)
