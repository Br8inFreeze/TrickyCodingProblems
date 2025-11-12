# Job Execution Problem

## 📝 Problem Description

There are `n` jobs that can be executed in parallel on a processor. The execution time required for the `i`-th job is given by the array `executionTime[i]`.

To speed up the process, the following strategy is used:

In a single **Operation**, one job is chosen as the **major job**. This major job is executed for `x` seconds, while all other active jobs are executed for `y` seconds, where it's guaranteed that `y < x`.

A job is considered **complete** when its total accumulated execution time is greater than or equal to its required `executionTime[i]`. Once a job is complete, it is removed from the pool of active jobs.

The objective is to find the **minimum number of operations** required to completely execute all `n` jobs, assuming the major job is chosen optimally in each step.

---

## ✨ Example

Let's walk through an example to illustrate the process.

**Inputs:**
* `n = 5`
* `executionTime = [3, 4, 1, 7, 6]`
* `x = 4`
* `y = 2`

An optimal strategy, using 1-based indexing for the jobs, would be as follows:

**Operation 1:**
* **Choose Major Job:** Job 4 (initial time: 7)
* **Action:** Job 4 is executed for `x=4` seconds, and all other jobs (1, 2, 3, 5) are executed for `y=2` seconds.
* **Resulting `executionTime`:** `[3-2, 4-2, 1-2, 7-4, 6-2]` which simplifies to `[1, 2, -1, 3, 4]`.
* **Status:** Job 3 is complete (since `1-2 <= 0`) and is removed from the pool.

**Operation 2:**
* **Choose Major Job:** Job 4 (remaining time: 3)
* **Action:** Job 4 is executed for `x=4`. The other active jobs (1, 2, 5) are executed for `y=2`.
* **Resulting `executionTime`:** `[1-2, 2-2, -1, 3-4, 4-2]` which simplifies to `[-1, 0, -1, -1, 2]`.
* **Status:** Jobs 1, 2, and 4 are now complete.

**Operation 3:**
* **Choose Major Job:** Job 5 (remaining time: 2)
* **Action:** Job 5 is executed for `x=4`. There are no other active jobs.
* **Resulting `executionTime`:** `[-1, 0, -1, -1, 2-4]` which simplifies to `[-1, 0, -1, -1, -2]`.
* **Status:** Job 5 is now complete.

All jobs have been executed. The minimum number of operations required is **3**.