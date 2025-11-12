# No Ancestor Subset Problem

## 📜 Problem Statement

Given a tree with `tree_nodes` nodes, where each node `i` has an associated `weight[i]`, find the maximum possible sum of weights of a subset of nodes. The tree is rooted at node 1.

A subset of nodes is considered **"good"** if for any pair of nodes in the subset, neither node is an ancestor of the other.

**Note:** A node `u` is an ancestor of node `v` if `u` lies on the direct path from the root to `v`.

---

## 📥 Input Format

The input consists of the following:
* `tree_nodes`: An integer representing the total number of nodes in the tree.
* `tree_from`: A list of integers representing the starting nodes of the edges.
* `tree_to`: A list of integers representing the ending nodes of the edges.
* `weight`: A list of integers where `weight[i]` is the weight of the `(i+1)`-th node.

---

## 📤 Output Format

Return a single integer representing the **maximum sum of weights** of a "good" subset.

---

## ✨ Example

### Input
* `tree_nodes = 3`
* `tree_from = [1, 1]`
* `tree_to = [2, 3]`
* `weight = [2, 2, 1]`

### Tree Structure
This input describes a simple tree:
* Node 1 (root) is connected to Node 2.
* Node 1 (root) is connected to Node 3.