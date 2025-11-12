def find_shortest_distance_inversions(s1: str, s2: str) -> int:
    """
    Solves the problem by counting inversions.
    Time: O(n^2) - Dominated by the nested loop for inversion counting.
    Space: O(n) - For the map and the positions list.
    """
    n = len(s1)
    # 1. Create a map of char -> target index from s2
    char_map_s2 = {char: index for index, char in enumerate(s2)}
    # 2. Create a list of the target positions for s1's chars
    positions = [char_map_s2[c] for c in s1]
    # 3. Count inversions in the 'positions' array
    # inversion is a pair of i, j where i < j but positions[i] > positions[j]
    inversions = 0
    for i in range(n):
        for j in range(i + 1, n):
            if positions[i] > positions[j]:
                inversions += 1
    return inversions

# Example:
s1 = "BCAD"
s2 = "CDAB"
print(f"Distance: {find_shortest_distance_inversions(s1, s2)}")
# Output: Distance: 4
