public class JobExecution {

    /**
     * Checks if it's possible to complete all jobs within 'k' operations.
     *
     * @param k             The number of operations to check.
     * @param executionTime An array of execution times for each job.
     * @param x             The execution time for a major job.
     * @param y             The execution time for a minor job.
     * @return True if 'k' operations are sufficient, false otherwise.
     */
    private static boolean isPossible(long k, int[] executionTime, int x, int y) {
        // In 'k' operations, every job gets a base reduction of k * y.
        // We must cast to long to prevent overflow if k or y are large.
        long baseReduction = k * y;
        
        // We have a total of 'k' major job slots to distribute.
        long majorSlotsNeeded = 0;
        
        // The extra benefit of being a major job instead of a minor one.
        long majorJobAdvantage = x - y;

        for (int time : executionTime) {
            // If the base reduction is enough, this job needs 0 major slots.
            if (time > baseReduction) {
                // This is the remaining time that must be cleared by being a major job.
                long remainingTime = (long) time - baseReduction;
                
                // Calculate how many major slots this job requires using ceiling division.
                // The formula for integer ceiling division is: (a + b - 1) / b
                long slots = (remainingTime + majorJobAdvantage - 1) / majorJobAdvantage;
                majorSlotsNeeded += slots;
            }
        }
        
        // If the total required major slots is less than or equal to the 'k'
        // slots we have available, then it's possible.
        return majorSlotsNeeded <= k;
    }

    /**
     * Finds the minimum number of operations to complete all jobs using binary search.
     *
     * @param executionTime An array of execution times for each job.
     * @param x             The execution time for a major job.
     * @param y             The execution time for a minor job.
     * @return The minimum number of operations required.
     */
    public static long minOperations(int[] executionTime, int x, int y) {
        long low = 0;
        // A safe upper bound for the number of operations. A large number like
        // 2 * 10^14 is sufficient for most competitive programming constraints.
        long high = 2_000_000_000_000_000L; // Using underscores for readability
        long ans = high;

        while (low <= high) {
            long mid = low + (high - low) / 2;
            
            if (isPossible(mid, executionTime, x, y)) {
                // 'mid' is a potential answer. Let's try for an even smaller one.
                ans = mid;
                high = mid - 1;
            } else {
                // 'mid' is not enough operations, so we need more.
                low = mid + 1;
            }
        }
        return ans;
    }

    // Main method to test the solution with the example from the problem description.
    public static void main(String[] args) {
        int[] executionTime = {3, 4, 1, 7, 6};
        int x = 4;
        int y = 2;

        long result = minOperations(executionTime, x, y);
        System.out.println("Minimum number of operations: " + result);
        // Expected output: Minimum number of operations: 3
    }
}
