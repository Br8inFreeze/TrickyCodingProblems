# Largest K-Digit Subsequence

**Problem:**  
Given a digit string `S` of length `N`, find a subsequence of exactly `K` digits (preserving relative order) such that the resulting `K`-digit number is **as large as possible**.

- A *subsequence* keeps the original order but may skip characters.
- Leading zeros are allowed.
- `0 ≤ K ≤ N`.

---

## Examples

- `S = "1"`, `K = 1` → **"1"**  
  Single digit.

- `S = "10"`, `K = 1` → **"1"**  
  Zero included.

- `S = "0000"`, `K = 2` → **"00"**  
  All zeros.

- `S = "1000"`, `K = 3` → **"100"**  
  Leading zeros allowed in subsequence.

- `S = "98765"`, `K = 2` → **"98"**  
- `S = "98765"`, `K = 3` → **"987"**  
- `S = "98765"`, `K = 4` → **"9876"**

- `S = "19191"`, `K = 2` → **"91"**  
- `S = "19191"`, `K = 3` → **"991"**  
- `S = "19191"`, `K = 4` → **"9191"**

---

## Input / Output

- **Input:**  
  - String `S` consisting of digits `'0'`–`'9'`  
  - Integer `K` with `0 ≤ K ≤ len(S)`

- **Output:**  
  - A string representing the lexicographically largest subsequence of length `K`.

---

## Notes

- The optimal subsequence is the lexicographically largest among all subsequences of length `K`.
- A greedy **monotonic (non-increasing) stack** achieves `O(N)` time and `O(K)` space.

---

## (Optional) Reference Function Signature

```python
def max_subsequence_number(S: str, K: int) -> str:
    ...
