# Shortest Distance Between Two Permutation Strings (Adjacent Swaps)

## Problem

Given two strings `s` and `t`:

1. Each string contains **no duplicate characters**.
2. The two strings are **permutations** of each other (same set of characters, same length).

Define the **distance** between `s` and `t` as the **minimum number of adjacent-character swaps** required to transform `s` into `t`.

**Task:**  
Compute this shortest distance.

---

## Example

**Input:**  
`s = "BCAD"`  
`t = "CDAB"`

**Output:**  
`4`

**One optimal sequence of adjacent swaps (square brackets show the swapped pair):**

BCAD -> [BC]AD -> C[BA]D -> CA[BD] -> C[AD]B -> CDAB
start (1) (2) (3) (4) end

java
Copy code

Total swaps = **4**.

## Follow-up
Leetcode 3690
