---
layout: page
title: Auditing the provers
description: Soundness audit of FlashProve, a ZK prover for LLM inference (in progress)
importance: 1
category: ai security and verification
---

**Status:** in progress (since November 2026)

A zero-knowledge proof of inference says "this model produced this output". That claim is only as strong as the prover and verifier code behind it. If the circuit is under-constrained, or the verifier accepts something it shouldn't, a proof can pass for a computation that never happened.

This project audits the soundness of FlashProve, a ZK prover for LLM inference from EPFL.

**Done so far**

- Built the FlashProve verifier and ran it on toy proofs and on the example GPU proof: valid proofs are accepted, altered proof files are rejected.

**Next**

- Systematic soundness tests, comparing the C++ verifier with the Lean verifier.
- Write up the classes of bugs that matter for zkML: under- and over-constrained circuits, and bugs at the application level (what exactly is being proven about the model).

This builds on my earlier work on ZK circuit fuzzing ([zkFuzzer](https://github.com/mathcrypto/zkFuzzer)) and on ZK proof vulnerabilities.
