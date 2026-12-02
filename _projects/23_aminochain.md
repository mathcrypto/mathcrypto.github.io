---
layout: page
title: AminoChain biospecimen privacy
description: Protocol for donor privacy in a biospecimen marketplace (AminoChain, 2025–2026)
importance: 23
category: cryptography and security
---

At AminoChain I was protocol lead engineer, in a team of 12. The hard problem: keep donors' personal data anonymous while still letting health institutions contact them.

- Each sample has its own ID linked to the donor's identity. That link is encrypted client-side, with zero-knowledge proofs of inclusion.
- I designed the whole protocol for the Myasthenia Gravis Repository Initiative with ImYoo Health (at-home study and patient registry): patient PII/PHI encryption and contact with health institutions.
- I implemented the React Native patient app used to track biospecimens.
- I wrote smart contracts in Solidity and in Rust on Arbitrum Stylus, and applied Certora formal verification to a four-contract Solidity MVP (I wrote the CVL rules and invariants).
