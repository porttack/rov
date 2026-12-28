---
layout: page
title: Privacy Policy
permalink: /privacy/
---
<!--
DRAFT NOTES, delete before publishing
- Written by Claude, 2026-12-13, from an audit of what this site loads and stores (every page's scripts, links and browser storage), and modeled on the policy at learn.porttack.com/privacy/. The wording of the FERPA and children's sections is copied from that policy, not reviewed by a lawyer; those are legal claims for you to confirm.
- What I found: no accounts, forms, cookies or analytics; nothing kept in the browser; the slide pages load React and Babel from unpkg.com; the float lessons load Argo data and a photo from learn.porttack.com. CORRECTION 2026-12-14: the first version said there were no embedded videos. That was wrong: several slide decks (seagrass, floats, and others) already embedded YouTube players, which my audit missed because the decks build their players in JavaScript. The Videos section above was added then.
- Not checked: how GitHub, unpkg.com or the DNS provider log requests. I did not claim anything about them beyond that they see ordinary request information.
- If you add a form, analytics, a video embed or browser storage, this page has to change first.
-->

Effective date: December 13, 2026. Updated December 28, 2026.

## Short version

This site does not collect, store, or transmit any personal information from anyone who visits it. There are no accounts, no forms, no cookies, and no analytics or tracking scripts. It keeps nothing in your browser. Every page is a static file with nowhere for visitor data to go.

A few things are worth knowing. The slide pages load a few code libraries from another site, unpkg.com. Some lessons and slides show a YouTube video. And a few lessons load data or a photo from [learn.porttack.com](https://learn.porttack.com), a companion site run by the same teacher. The Hurricane Map Tool also has two map backgrounds you can switch on, which load from NASA and OpenStreetMap. All of these are explained below.

## Why that is true, technically

This site is built with [Jekyll](https://jekyllrb.com/) and published through [GitHub Pages](https://pages.github.com/). At publish time every page is compiled once into a plain HTML file, and GitHub Pages serves those exact files to every visitor.

- **There is no server-side application.** No code runs per visitor on any server under anyone's control. Where a page runs code, such as the Hurricane Map Tool, Hurricane Path Practice or the RANGER 2027 Navigator, it runs inside your own browser.
- **There is no database.** There is nothing to write to and nothing that persists between visits.
- **There are no forms or submission handlers.** Nothing on this site asks a visitor to type in a name, an email address or anything else that is sent anywhere.
- **The entire site is public source.** Every file is in the public repository at [github.com/porttack/rov](https://github.com/porttack/rov). Anyone can check this policy by reading it, or by viewing a page's source in their browser.

## What is not on this site

- No user accounts or login of any kind
- No analytics, tracking pixels, or advertising code
- No cookies, and nothing saved in your browser's local storage
- No comment sections, quizzes, or file uploads
- No social media widgets

## The slide pages and unpkg.com

The lesson slide decks are web pages that use React and Babel, two open source code libraries. They load those files from [unpkg.com](https://unpkg.com), a public code host, instead of from this site. When a slide page opens, your browser asks unpkg.com for the files, so unpkg.com, and the network that serves it, can see your IP address, your browser type and which page asked, as with any request. Nothing you do on the slides is sent anywhere. The lessons themselves, the tools and the RANGER 2027 Navigator do not load code from other sites.

## Videos (YouTube)

Some lessons and slide decks show a video in a YouTube player. YouTube is run by Google. These pages use the "privacy-enhanced" player (`youtube-nocookie.com`), which YouTube says does not store information about you until you play the video. When a page with a player loads, your browser contacts YouTube, which sees your IP address and browser type, and if you play the video YouTube's own [privacy policy](https://policies.google.com/privacy) applies. Nothing else on the page is sent to YouTube.

## The Hurricane Map Tool's map backgrounds

If you check "Live satellite" in the [Hurricane Map Tool](/rov2027/maptool/), your browser loads a picture of that part of the world from NASA's imagery service (`gibs.earthdata.nasa.gov`). NASA's servers see the usual request details, such as your IP address and the area of the map in view. Nothing you typed is sent. "Street map background" loads map pictures from OpenStreetMap (`tile.openstreetmap.org`) in the same way. Both boxes are unchecked until you check them.

## Pages that use files from learn.porttack.com

The float lessons load real Argo float data and one photo from [learn.porttack.com](https://learn.porttack.com), and link to problem sets there. Opening those pages makes ordinary requests to that site, which is also hosted on GitHub Pages and has [its own privacy policy](https://learn.porttack.com/privacy/).

## The RANGER 2027 Navigator and the other tools

The Navigator (`/ranger2027/`, not linked from the site for now) searches its content inside your browser. It uses no AI service and makes no network requests while you use it. The planning page keeps what you type in the page's address, after the `#`, which stays in your browser unless you copy the link and share it. The Hurricane Map Tool and Hurricane Path Practice also run entirely in your browser. A file they let you save is written to your own device when you ask.

## Hosting and standard web server logs

This site is hosted by GitHub, Inc. through GitHub Pages. Like any web host, GitHub's infrastructure processes basic connection information (such as IP address, browser type and requested page) to deliver files. That is standard web server operation by the hosting provider. It is not collected or seen by whoever writes this site's content. GitHub's handling of that information is described in [GitHub's Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement), which governs GitHub's infrastructure, not this policy.

## Student information

This site collects no student-identifiable information and stores no grades, assignments or student work on any server. The lessons, worksheets and templates are instructional material, not records about any individual student. Because it collects no personally identifiable student information, its use does not implicate the disclosure or consent requirements of the Family Educational Rights and Privacy Act (FERPA).

## Links to other sites

Some pages link to outside resources, such as the MATE ROV Competition and SeaMATE sites, competition manuals, Creative Commons license text and the companion sites [learn.porttack.com](https://learn.porttack.com), [slvrov.porttack.com](https://slvrov.porttack.com) and [rovsim.porttack.com](https://rovsim.porttack.com). Those sites have their own privacy practices, which this policy does not cover.

## Children's privacy

Because this site collects no personal information from any visitor, it does not knowingly collect personal information from children under 13. There is no consent mechanism because there is nothing to consent to.

## Changes to this policy

If this site ever adds something that changes what is described above (a form, a comment system, analytics, saving anything in your browser, an embedded video or similar), this page will be updated first, with a new effective date, before that feature goes live. The history of this page is public in the [site's repository](https://github.com/porttack/rov/commits/main/privacy.md).

## Questions

Questions about this policy can be filed as an issue on the [public repository for this site](https://github.com/porttack/rov/issues).
