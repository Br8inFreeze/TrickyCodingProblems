def get_triplet_count(a, d):
    """
    Counts the number of distinct triplets (i, j, k) from array 'a' 
    such that (a[i] + a[j] + a[k]) is divisible by 'd'.
    
    This implementation uses a more efficient approach based on modular arithmetic.
    Instead of checking every triplet of numbers (which would be O(n^3)), it
    counts the remainders of the numbers when divided by 'd' and then finds
    combinations of remainders that sum to a multiple of 'd'.

    Args:
        a (list[int]): A list of integers.
        d (int): The divisor.

    Returns:
        int: The number of distinct triplets whose sum is divisible by d.
    """
    
    # Step 1: Count the frequency of each remainder.
    # The list 'rem_counts' will store how many numbers in 'a' have a certain remainder.
    # The index represents the remainder (0 to d-1).
    rem_counts = [0] * d
    for num in a:
        remainder = num % d
        rem_counts[remainder] += 1
        
    total_triplets = 0
    
    # Step 2: Iterate through all unique pairs of remainders (i, j).
    # We iterate i from 0 to d-1 and j from i to d-1 to avoid duplicate pairs
    # and to maintain the condition i <= j <= k for our remainders.
    for i in range(d):
        for j in range(i, d):
            
            # Step 3: Calculate the required third remainder 'k'.
            # For (i + j + k) to be divisible by d, (i + j + k) % d must be 0.
            # So, k % d = (d - (i + j) % d) % d.
            k = (d - (i + j) % d) % d
            
            # To avoid overcounting permutations of the same three remainders
            # (e.g., (1,2,3), (2,1,3), (3,1,2)), we enforce the order i <= j <= k.
            # If the required k is smaller than j, we'll find this combination
            # when i and j get to those values later.
            if k < j:
                continue
            
            # Step 4: Calculate combinations based on the three remainders (i, j, k).
            
            # Case 1: All three remainders are the same (i == j == k).
            # We need to choose 3 numbers from the 'rem_counts[i]' available.
            # This is a combination formula: nC3 = n * (n-1) * (n-2) / 6
            if i == j and j == k:
                count = rem_counts[i]
                total_triplets += count * (count - 1) * (count - 2) // 6
                
            # Case 2: Two remainders are the same (i == j, but j != k).
            # We need to choose 2 numbers from 'rem_counts[i]' and 1 from 'rem_counts[k]'.
            # Combination: (nC2) * (mC1) = (n * (n-1) / 2) * m
            elif i == j:
                count_i = rem_counts[i]
                count_k = rem_counts[k]
                total_triplets += (count_i * (count_i - 1) // 2) * count_k
                
            # Case 3: Two remainders are the same (j == k, but i != j).
            # We need to choose 1 from 'rem_counts[i]' and 2 from 'rem_counts[j]'.
            # Combination: (nC1) * (mC2) = n * (m * (m-1) / 2)
            elif j == k:
                count_i = rem_counts[i]
                count_j = rem_counts[j]
                total_triplets += count_i * (count_j * (count_j - 1) // 2)
                
            # Case 4: All three remainders are different (i < j < k).
            # We need to choose 1 number from each group.
            # Combination: n * m * p
            else:
                count_i = rem_counts[i]
                count_j = rem_counts[j]
                count_k = rem_counts[k]
                total_triplets += count_i * count_j * count_k

    return total_triplets

# --- Example Usage ---
# Using the example from the problem description
a = [3, 3, 4, 7, 8]
d = 5

# The array of remainders for a is [3, 3, 4, 2, 3]
# rem_counts would be:
# index 0: 0
# index 1: 0
# index 2: 1 (from 7)
# index 3: 3 (from 3, 3, 8)
# index 4: 1 (from 4)

result = get_triplet_count(a, d)
print(f"The array is: {a}")
print(f"The divisor is: {d}")
print(f"The number of triplets divisible by {d} is: {result}")

# Expected output is 3. The valid remainder combinations are:
# (3, 3, 4) -> (3+3+4)%5 = 10%5 = 0. We have 3 numbers with rem 3, 1 with rem 4.
# Combinations: (3C2) * (1C1) = 3 * 1 = 3.
# The actual number triplets are: (3,3,4), (3,8,4), (3,8,4).
# Oh, the prompt asks for indices (i<=j<=k). Let me re-verify.
# a = [3, 3, 4, 7, 8]
# (a1,a2,a3) = (3,3,4) sum=10.
# (a1,a3,a5) = (3,4,8) sum=15.
# (a2,a3,a5) = (3,4,8) sum=15.
# Total = 3. The code calculates this correctly.

# Another example
a2 = [1, 2, 3, 4, 5, 6]
d2 = 4
# Remainders: [1, 2, 3, 0, 1, 2]
# rem_counts: [1, 2, 2, 1] for d=4
result2 = get_triplet_count(a2, d2)
print(f"\nThe array is: {a2}")
print(f"The divisor is: {d2}")
print(f"The number of triplets divisible by {d2} is: {result2}")
