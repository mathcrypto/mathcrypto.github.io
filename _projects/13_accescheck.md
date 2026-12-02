---
layout: page
title: AccèsCheck
description: Find a medical practice whose entrance you can actually use (#ParisDevDayHack)
importance: 13
category: ai engineering
github: https://github.com/mathcrypto/accescheck
---

Built in October 2026 with my teammate Noé at the #ParisDevDayHack, organised by the OpenAI DevDay Exchange Paris community.

**Problem.** Booking platforms show a practice's accessibility only if the practitioner filled it in, and many leave it blank. A wheelchair user can book a dentist and find a step at the entrance on the day. France already publishes this data: Accès Libre lists entrances, routes and equipment for about 20,000 healthcare facilities.

**What it does.** You describe your needs in your own words. An agent turns them into criteria that can be checked against Accès Libre. Practices are ranked on documented access first, then distance, then public reviews. AccèsCheck never calls a place "accessible": each fact is marked as declared, unknown or to be confirmed, and practices with a known obstacle are removed from the list.

Live: [accescheck.vercel.app](https://accescheck.vercel.app) · Code: [github.com/mathcrypto/accescheck](https://github.com/mathcrypto/accescheck)
