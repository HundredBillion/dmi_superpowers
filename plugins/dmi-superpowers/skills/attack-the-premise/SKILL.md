---
name: attack-the-premise
description: Use when two or more fixes that share one assumption have failed the same gate — the fixes are right-shaped but the same thing keeps going wrong
---

# Attack the Premise

## Overview

When fixes fail the same gate, the suspect is the premise, not the fixes. The premise is the single sentence every failed fix assumed. Testing the premise is cheaper than another fix that assumes it.

## Steps

1. Write the premise down: one sentence, specific, falsifiable.
2. Find an observation that would come out differently if the premise were false.
3. Make the observation: run the code, read the data, check the distribution of failures.
4. If the evidence contradicts the premise, do not start the next fix. Look for what the failures share that the premise did not predict.
5. Change what puts the losing part on the losing side. Do not add a mechanism that cleans up after it.

## Hand-Back

- The premise, in one sentence.
- The observation that would falsify it, and what the run showed.
- The evidence: the run or data.
- The new premise, or the explicit statement that no falsifying observation exists.

## Iron Law

Do not start the next fix before the premise is written and tested. If the premise cannot be written down in one sentence, the problem is not understood yet.
