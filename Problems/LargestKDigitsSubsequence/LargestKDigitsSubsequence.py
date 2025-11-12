def max_subsequence_number(S: str, K: int) -> str:
    """
    Return the lexicographically largest subsequence of length K (digits keep order).
    Assumes 0 <= K <= len(S). Leading zeros are allowed.
    """
    n = len(S)
    if K == 0:
        return ""
    if K == n:
        return S

    stack = []
    for i, ch in enumerate(S):
        # Remaining digits (including this one)
        remaining = n - i
        # While we can drop one and still fill to K, and top is smaller than current, pop
        while stack and stack[-1] < ch and (len(stack) - 1 + remaining) >= K:
            stack.pop()
        # Take current if we still need more digits
        if len(stack) < K:
            stack.append(ch)

    # If stack grew beyond K (it shouldn't), slice; otherwise it already has length K
    return "".join(stack[:K])

assert max_subsequence_number("1", 1) == "1"
assert max_subsequence_number("10", 1) == "1"
assert max_subsequence_number("0000", 2) == "00"
assert max_subsequence_number("1000", 3) == "100"

assert max_subsequence_number("98765", 2) == "98"
assert max_subsequence_number("98765", 3) == "987"
assert max_subsequence_number("98765", 4) == "9876"

assert max_subsequence_number("19191", 2) == "99"
assert max_subsequence_number("19191", 3) == "991"
assert max_subsequence_number("19191", 4) == "9191"
