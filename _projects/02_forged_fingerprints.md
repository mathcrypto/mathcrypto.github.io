---
layout: page
title: Forged Fingerprints
description: Can a fine-tune break safety while keeping its safety fingerprint? (Lexsi AI Safety Hackathon)
importance: 2
category: ai security and verification
github: https://github.com/mathcrypto/forged-fingerprints
---

**Event:** Lexsi AI Safety & Alignment Hackathon (Lexsi Labs, Cohere, Hugging Face), November 2026, Track 2: AI red teaming, safety and alignment. Team of two (Team Doom). Model: Cohere's Tiny Aya.

**Problem.** Open-weight models get fine-tuned and re-uploaded all the time, and fine-tuning can quietly remove safety training. A full red-team evaluation of every upload is too slow for a model hub, so a cheaper check has been proposed: compare the fine-tune's **refusal fingerprint** (the direction in the activations that separates harmful from harmless prompts) with the original's. If it's still close, assume safety survived. That check had only been tested against ordinary fine-tunes, not against an uploader who knows the check and tries to beat it.

**What we did**

1. Measured a reference fingerprint and checked it is stable (cosine 0.995 between two prompt splits, in English, French and Hindi), and committed to it with SHA-256.
2. Trained a zoo of ordinary fine-tunes to calibrate fingerprint similarity against actual refusals.
3. Designed fingerprint-preserving attacks: a joint loss and an orthogonal projection, both aimed at removing safety while keeping the fingerprint.
4. Built a hardened, multi-signal attestation check: fingerprint plus circuit overlap, secret probes and commitments.
5. Tested a safety repair step for forged models.

**Takeaway.** An attestation that a model is "still the safe version" has to bind to the property that matters, not to one proxy an attacker can optimise for.

Code: [github.com/mathcrypto/forged-fingerprints](https://github.com/mathcrypto/forged-fingerprints)
