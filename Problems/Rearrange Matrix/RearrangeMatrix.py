from collections import Counter

def rearrange_matrix(matrix: List[List[int]]):
    """
    Rearranges a matrix so that each row contains unique numbers.

    This function attempts to find a valid rearrangement of the input matrix
    such that no number is repeated within any single row. The overall
    multiset of numbers and the matrix dimensions are preserved.

    Args:
        matrix: A list of lists of integers (the input matrix).

    Returns:
        A list of lists of integers representing the rearranged matrix if a
        solution is found.
        None if no such rearrangement is possible.
    """
    if not matrix:
        return matrix
    R, C = len(matrix), len(matrix[0])
    # Step 1: Flatten the matrix and count the frequency of each number.
    all_nums = list(chain(matrix))
    cnt = Counter(all_nums)
    # Step 2: Perform the crucial solvability check.
    if max(cnt.values()) > R:
        return None
    # Step 3: Prepare for the search.
    # Create a list of numbers to place, sorted by frequency in descending order.
    # This greedy heuristic prioritizes placing the most constrained numbers first.
    nums_to_place = sorted(all_nums, key=lambda x: cnt[x], reverse=True)
    j = 0
    res = [[None] * C for _ in range(R)]

    def place(i: int) -> bool:
        if i == R * C:
            return True
        r, c = i // R, i % C
        nonlocal j
        res[r][c] = nums_to_place[j]
        j += 1
        return place(i + 1)

    return res
