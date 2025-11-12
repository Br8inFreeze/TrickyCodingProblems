package Problems.CountingTriplets;

import java.util.List;
import java.util.Arrays;

public class CountingTriplets {

    /**
     * Counts the number of distinct triplets (i, j, k) from array 'a' 
     * such that (a[i] + a[j] + a[k]) is divisible by 'd'.
     * * This implementation uses a more efficient approach based on modular arithmetic.
     * Instead of checking every triplet of numbers (which would be O(n^3)), it
     * counts the remainders of the numbers when divided by 'd' and then finds
     * combinations of remainders that sum to a multiple of 'd'.
     *
     * @param a A list of integers.
     * @param d The divisor.
     * @return The number of distinct triplets whose sum is divisible by d.
     */
    public static long getTripletCount(List<Integer> a, int d) {
        // Step 1: Count the frequency of each remainder.
        // The array 'remCounts' will store how many numbers in 'a' have a certain remainder.
        // The index represents the remainder (0 to d-1).
        long[] remCounts = new long[d];
        for (int num : a) {
            int remainder = num % d;
            remCounts[remainder]++;
        }
        
        long totalTriplets = 0;
        
        // Step 2: Iterate through all unique pairs of remainders (i, j).
        // We iterate i from 0 to d-1 and j from i to d-1 to avoid duplicate pairs
        // and to maintain the condition i <= j <= k for our remainders.
        for (int i = 0; i < d; i++) {
            for (int j = i; j < d; j++) {
                
                // Step 3: Calculate the required third remainder 'k'.
                // For (i + j + k) to be divisible by d, (i + j + k) % d must be 0.
                // So, k % d = (d - (i + j) % d) % d.
                int k = (d - (i + j) % d) % d;
                
                // To avoid overcounting permutations of the same three remainders
                // (e.g., (1,2,3), (2,1,3), (3,1,2)), we enforce the order i <= j <= k.
                // If the required k is smaller than j, we'll find this combination
                // when i and j get to those values later.
                if (k < j) {
                    continue;
                }
                
                // Step 4: Calculate combinations based on the three remainders (i, j, k).
                
                // Case 1: All three remainders are the same (i == j == k).
                // We need to choose 3 numbers from the 'remCounts[i]' available.
                // This is a combination formula: nC3 = n * (n-1) * (n-2) / 6
                if (i == j && j == k) {
                    long count = remCounts[i];
                    totalTriplets += count * (count - 1) * (count - 2) / 6;
                
                // Case 2: Two remainders are the same (i == j, but j != k).
                // We need to choose 2 from 'remCounts[i]' and 1 from 'remCounts[k]'.
                // Combination: (nC2) * (mC1) = (n * (n-1) / 2) * m
                } else if (i == j) {
                    long count_i = remCounts[i];
                    long count_k = remCounts[k];
                    totalTriplets += (count_i * (count_i - 1) / 2) * count_k;
                
                // Case 3: Two remainders are the same (j == k, but i != j).
                // We need to choose 1 from 'remCounts[i]' and 2 from 'remCounts[j]'.
                // Combination: (nC1) * (mC2) = n * (m * (m-1) / 2)
                } else if (j == k) {
                    long count_i = remCounts[i];
                    long count_j = remCounts[j];
                    totalTriplets += count_i * (count_j * (count_j - 1) / 2);
                    
                // Case 4: All three remainders are different (i < j < k).
                // We need to choose 1 number from each group.
                // Combination: n * m * p
                } else {
                    long count_i = remCounts[i];
                    long count_j = remCounts[j];
                    long count_k = remCounts[k];
                    totalTriplets += count_i * count_j * count_k;
                }
            }
        }
        
        return totalTriplets;
    }

    // --- Example Usage ---
    public static void main(String[] args) {
        // Using the example from the problem description
        List<Integer> a = Arrays.asList(3, 3, 4, 7, 8);
        int d = 5;
        long result = getTripletCount(a, d);
        System.out.println("The array is: " + a);
        System.out.println("The divisor is: " + d);
        System.out.println("The number of triplets divisible by " + d + " is: " + result);

        // Another example
        List<Integer> a2 = Arrays.asList(1, 2, 3, 4, 5, 6);
        int d2 = 4;
        long result2 = getTripletCount(a2, d2);
        System.out.println("\nThe array is: " + a2);
        System.out.println("The divisor is: " + d2);
        System.out.println("The number of triplets divisible by " + d2 + " is: " + result2);
    }
}
