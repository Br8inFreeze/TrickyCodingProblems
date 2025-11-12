import math

def min_operations(executionTime, x, y):
    """
    Finds the minimum number of operations to complete all jobs using binary search.

    Args:
        executionTime (list[int]): A list of execution times for each job.
        x (int): The execution time for a major job in one operation.
        y (int): The execution time for a minor job in one operation.

    Returns:
        int: The minimum number of operations required.
    """

    # This helper function checks if it's possible to complete all jobs within 'k' operations.
    def is_possible(k):
        """Checks if all jobs can be finished in 'k' operations."""
        # In 'k' operations, every job is a minor job 'k' times by default,
        # receiving a total reduction of k * y.
        base_reduction = k * y
        
        # We have a total of 'k' major job slots to distribute.
        major_slots_needed = 0
        
        # The extra benefit of being a major job instead of a minor one.
        major_job_advantage = x - y

        for time in executionTime:
            # If the base reduction is enough, this job needs 0 major slots.
            if time > base_reduction:
                # This is the remaining time that must be cleared by being a major job.
                remaining_time = time - base_reduction
                
                # Calculate how many major slots this job requires.
                # This is ceiling division: ceil(a / b) is equivalent to (a + b - 1) // b
                # in integer arithmetic.
                slots = (remaining_time + major_job_advantage - 1) // major_job_advantage
                major_slots_needed += slots
        
        # If the total number of major slots required by all jobs is less than
        # or equal to the 'k' slots we have available, then it's possible.
        return major_slots_needed <= k

    # Binary search for the smallest 'k' that works.
    low = 0
    # A safe upper bound for the number of operations. For a job with time T,
    # it would take at most ceil(T/y) operations if y > 0. A large number works well.
    high = max(executionTime) // y + 1
    ans = high

    while low <= high:
        mid = low + (high - low) // 2
        
        if is_possible(mid):
            # 'mid' is a potential answer. Let's try for an even smaller one.
            ans = mid
            high = mid - 1
        else:
            # 'mid' is not enough operations, so we need more.
            low = mid + 1
            
    return ans

# Example from the problem description:
n = 5
executionTime = [3, 4, 1, 7, 6]
x = 4
y = 2

result = min_operations(executionTime, x, y)
print(f"Minimum number of operations: {result}")
# Expected output: Minimum number of operations: 3