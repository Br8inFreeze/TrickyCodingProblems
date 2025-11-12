from functools import cache
from typing import List
from collections import defaultdict

def no_ancestor_subset(treenodes: int, tree_from: List[int], tree_to: List[int], weight: List[int]) -> int:
    g = defaultdict(list)
    for u, v in zip(tree_from, tree_to):
        g[u].append(v)
    weight = [0] + weight    

    @cache
    def dfs(node):
        """
        Recursively calculates the max weight for the subtree at `node`.
        
        Returns:
            A tuple: (max_sum_if_node_is_included, max_sum_if_node_is_excluded)
        """
        # Case 1: include current node
        include_sum = weight[node]
        # Case 2: exclude current node
        exclude_sum = 0
        for child in g[node]:
            child_include, child_exclude = dfs(child)
            include_sum += child_exclude
            exclude_sum += max(child_include, child_exclude)
        return (include_sum, exclude_sum)
    
    return max(dfs(1))

# Example Usage:
tree_nodes = 3
tree_from = [1, 1]
tree_to = [2, 3]
weight = [2, 2, 1]

max_sum = no_ancestor_subset(tree_nodes, tree_from, tree_to, weight)
print(f"The maximum sum of weights for a good subset is: {max_sum}")
# Expected Output: The maximum sum of weights for a good subset is: 3
