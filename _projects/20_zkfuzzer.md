---
layout: page
title: zkFuzzer
description: Security testing tool for Circom ZK circuits
importance: 20
category: cryptography and security
github: https://github.com/mathcrypto/zkFuzzer
---

A fuzzer for Circom circuits that combines dynamic testing with constraint analysis:

- compiles the circuit to WASM and R1CS,
- generates valid and mutated inputs to check that invalid inputs are rejected and valid ones give the expected witness,
- analyses the R1CS constraint graph to find structural weaknesses,
- targets common ZK bugs such as unconstrained variables and unsafe component reuse.

The repo includes a case study on a zkVoting circuit, linking what the fuzzer found automatically with a manual analysis.

Code: [github.com/mathcrypto/zkFuzzer](https://github.com/mathcrypto/zkFuzzer)
