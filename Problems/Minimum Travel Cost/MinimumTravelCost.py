import heapq
import sys

def getMinCost(g_nodes, g_from, g_to, g_weight, arr, A, B):
    """
    Calculates the minimum cost to travel from city A to city B using a modified
    Dijkstra's algorithm.

    The state in the priority queue is expanded to (cost, current_city, fuel_source_city)
    to account for the variable cost of fuel.
    """
    
    # --- 1. Graph Representation ---
    # Create an adjacency list to represent the cities and roads.
    # The graph stores tuples of (neighbor_city, fuel_required).
    graph = [[] for _ in range(g_nodes + 1)]
    for i in range(len(g_from)):
        # Roads are bidirectional
        graph[g_from[i]].append((g_to[i], g_weight[i]))
        graph[g_to[i]].append((g_from[i], g_weight[i]))

    # --- 2. Initialization ---
    # `dist[i][j]` will store the minimum cost to reach city `i`
    # using fuel purchased at city `j`.
    infinity = sys.maxsize
    dist = [[infinity] * (g_nodes + 1) for _ in range(g_nodes + 1)]

    # The priority queue will store tuples of:
    # (cost, current_city, fuel_source_city)
    pq = []

    # --- 3. Set Starting State ---
    # To start, we are at city A. The only fuel we can use is from city A.
    # The cost to be in this initial state is 0.
    dist[A][A] = 0
    heapq.heappush(pq, (0, A, A))

    # --- 4. Modified Dijkstra's Algorithm ---
    while pq:
        cost, current_city, fuel_city = heapq.heappop(pq)

        # If we have already found a cheaper path to this state, skip.
        if cost > dist[current_city][fuel_city]:
            continue

        # --- Action 1: Travel to Neighbors ---
        # Explore traveling to all neighbors using the current fuel source.
        current_fuel_price = arr[fuel_city - 1]
        for neighbor, fuel_needed in graph[current_city]:
            new_cost = cost + fuel_needed * current_fuel_price
            
            # If this path is cheaper, update the distance and push to the queue.
            if new_cost < dist[neighbor][fuel_city]:
                dist[neighbor][fuel_city] = new_cost
                heapq.heappush(pq, (new_cost, neighbor, fuel_city))

        # --- Action 2: Switch Fuel Source (Refuel) ---
        # At `current_city`, we can decide to start using its fuel if it's cheaper.
        # This is a "free" action that changes our state for future travel.
        if arr[current_city - 1] < current_fuel_price:
            new_fuel_city = current_city
            
            # The cost to be at `current_city` remains the same, but we now have
            # a new, cheaper fuel source for subsequent travel.
            if cost < dist[current_city][new_fuel_city]:
                dist[current_city][new_fuel_city] = cost
                heapq.heappush(pq, (cost, current_city, new_fuel_city))

    # --- 5. Determine Final Answer ---
    # The minimum cost to reach city B is the minimum of all costs to get there,
    # regardless of which city's fuel was used for the final leg of the journey.
    min_final_cost = min(dist[B])

    return min_final_cost if min_final_cost != infinity else -1

# --- Example Usage ---
if __name__ == '__main__':
    g_nodes = 5
    g_from = [4, 5, 4, 1, 3, 4, 4]
    g_to = [1, 3, 5, 5, 1, 2, 3]
    g_weight = [1, 1, 8, 1, 3, 9, 5]
    arr = [9, 11, 3, 2, 10]
    A = 3
    B = 2

    min_cost = getMinCost(g_nodes, g_from, g_to, g_weight, arr, A, B)
    print(f"The minimum cost to travel from city {A} to city {B} is: {min_cost}")

    # --- Another Test Case ---
    g_nodes_2 = 3
    g_from_2 = [1, 2]
    g_to_2 = [2, 3]
    g_weight_2 = [10, 10]
    arr_2 = [10, 1, 10]
    A_2 = 1
    B_2 = 3
    
    min_cost_2 = getMinCost(g_nodes_2, g_from_2, g_to_2, g_weight_2, arr_2, A_2, B_2)
    print(f"The minimum cost to travel from city {A_2} to city {B_2} is: {min_cost_2}") # Expected: 20
