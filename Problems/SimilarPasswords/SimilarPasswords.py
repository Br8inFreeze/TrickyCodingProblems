def countMinimumOperations(password: str) -> int:
    """
    Calculates the minimum operations using a pre-computed cost table.
    """
    vowels = {'a', 'e', 'i', 'o', 'u'}
    n = len(password)
    target_count = n // 2

    # --- Your Optimization: Pre-computation Step ---
    # Create the cost lookup table once.
    cost_to_vowel = [0] * 26
    vowel_codes = [ord(v) for v in vowels]
    for i in range(26):
        current_char_code = ord('a') + i
        # Find min distance from the current char to any vowel
        min_dist = min(abs(current_char_code - vc) for vc in vowel_codes)
        cost_to_vowel[i] = min_dist
    # ----------------------------------------------

    vowel_chars = []
    consonant_chars = []
    for char in password:
        if char in vowels:
            vowel_chars.append(char)
        else:
            consonant_chars.append(char)

    vowel_count = len(vowel_chars)

    if vowel_count == target_count:
        return 0

    if vowel_count > target_count:
        k = vowel_count - target_count
        return k

    # Case: Too many consonants
    if vowel_count < target_count:
        k = target_count - vowel_count
        
        costs = []
        for c in consonant_chars:
            # --- The Change: Use the lookup table ---
            # Instead of re-calculating, just look up the pre-computed cost.
            cost = cost_to_vowel[ord(c) - ord('a')]
            costs.append(cost)
            # ----------------------------------------
        
        costs.sort()
        return sum(costs[:k])

# --- Example Usage ---
print(f"Minimum operations for 'hack': {countMinimumOperations('hack')}")
# Expected output: 1