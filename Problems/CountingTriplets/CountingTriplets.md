# Count Triplets with Sum Divisible by D

## Problem Description

You are given an integer array `a` of size `n` and an integer value `d`. The array is 1-indexed.

Your task is to count the number of distinct triplets of indices `(i, j, k)` such that `1 <= i <= j <= k <= n` and the sum of the corresponding array elements `(a[i] + a[j] + a[k])` is divisible by `d`.

---

## Example

Let's consider the following example:

* `a = [3, 3, 4, 7, 8]`
* `d = 5`

The following triplets (using 1-based indexing) have a sum that is divisible by `d = 5`:

* **Indices (1, 2, 3):** `a[1] + a[2] + a[3]` = `3 + 3 + 4 = 10`. `10` is divisible by `5`.
* **Indices (1, 3, 5):** `a[1] + a[3] + a[5]` = `3 + 4 + 8 = 15`. `15` is divisible by `5`.
* **Indices (2, 3, 5):** `a[2] + a[3] + a[5]` = `3 + 4 + 8 = 15`. `15` is divisible by `5`.

Since there are no other triplets whose sum is divisible by 5, the result is **3**.

---

## Function Description

Complete the function `getTripletCount` in the editor.

`getTripletCount` has the following parameters:
* `int a[n]`: an array of integers.
* `int d`: an integer.

**Returns:**
* `int`: the number of distinct triplets `(i, j, k)` satisfying the conditions.

---

## Constraints

* `3 <= n <= 10^3`
* `1 <= a[i] <= 10^9`
* `2 <= d <= 10^6`