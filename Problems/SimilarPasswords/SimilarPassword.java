package Problems.SimilarPasswords;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class SimilarPassword {

    /**
     * Calculates the minimum number of operations to make a password "similar"
     * using a pre-computed cost table.
     *
     * @param password The input string.
     * @return The minimum number of operations required.
     */
    public int countMinimumOperations(String password) {
        // --- 1. Pre-computation Step ---
        // Create a lookup table where costToVowel[i] stores the minimum cost
        // to change the i-th letter of the alphabet into a vowel.
        int[] costToVowel = new int[26];
        char[] vowels = {'a', 'e', 'i', 'o', 'u'};

        for (int i = 0; i < 26; i++) {
            char currentChar = (char) ('a' + i);
            int minDistance = Integer.MAX_VALUE;
            for (char v : vowels) {
                minDistance = Math.min(minDistance, Math.abs(currentChar - v));
            }
            costToVowel[i] = minDistance;
        }

        // --- 2. Segregate Characters ---
        // Separate the password's characters into vowels and consonants.
        List<Character> consonantChars = new ArrayList<>();
        int vowelCount = 0;
        for (char c : password.toCharArray()) {
            // A character is a vowel if its cost to become a vowel is 0.
            if (costToVowel[c - 'a'] == 0) {
                vowelCount++;
            } else {
                consonantChars.add(c);
            }
        }

        // --- 3. Main Logic ---
        int n = password.length();
        int targetCount = n / 2;

        // If the counts are already balanced, no work is needed.
        if (vowelCount == targetCount) {
            return 0;
        }

        // Case 1: Too many vowels
        if (vowelCount > targetCount) {
            int k = vowelCount - targetCount;
            // The cost to change any vowel to its nearest consonant is always 1.
            return k;
        }

        // Case 2: Too many consonants (implicitly vowelCount < targetCount)
        int k = targetCount - vowelCount;

        // Collect the costs for changing each consonant using the lookup table.
        List<Integer> costs = new ArrayList<>();
        for (char c : consonantChars) {
            costs.add(costToVowel[c - 'a']);
        }

        // To get the minimum total operations, perform the `k` cheapest changes.
        Collections.sort(costs);

        int totalOperations = 0;
        for (int i = 0; i < k; i++) {
            totalOperations += costs.get(i);
        }

        return totalOperations;
    }

    // Main method for testing
    public static void main(String[] args) {
        SimilarPassword solver = new SimilarPassword();
        
        System.out.println("Minimum operations for 'hack': " + solver.countMinimumOperations("hack"));
        // Expected output: 1
        
        System.out.println("Minimum operations for 'aeioub': " + solver.countMinimumOperations("aeioub"));
        // Expected output: 2
    }
}
