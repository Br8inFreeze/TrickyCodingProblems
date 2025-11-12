import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.PriorityQueue;

/**
 * Helper class to represent the state in the priority queue.
 * Each state includes the cost to reach it, the current city, and the city
 * providing the fuel.
 */
class State {
    long cost;
    int currentCity;
    int fuelCity;

    public State(long cost, int currentCity, int fuelCity) {
        this.cost = cost;
        this.currentCity = currentCity;
        this.fuelCity = fuelCity;
    }
}

/**
 * Helper class to represent a road (an edge in the graph).
 */
class Edge {
    int to;
    int weight;

    public Edge(int to, int weight) {
        this.to = to;
        this.weight = weight;
    }
}

public class MinimumTravelCost {

    /**
     * Calculates the minimum cost to travel from city A to city B using a modified
     * Dijkstra's algorithm.
     *
     * The state in the priority queue is expanded to (cost, current_city, fuel_source_city)
     * to account for the variable cost of fuel.
     *
     * @param gNodes   The number of cities.
     * @param gFrom    A list of starting cities for each road.
     * @param gTo      A list of ending cities for each road.
     * @param gWeight  A list of fuel weights for each road.
     * @param arr      A list of fuel costs for each city.
     * @param A        The starting city.
     * @param B        The destination city.
     * @return The minimum cost, or -1 if the destination is unreachable.
     */
    public static long getMinCost(int gNodes, List<Integer> gFrom, List<Integer> gTo, List<Integer> gWeight, List<Integer> arr, int A, int B) {
        
        // --- 1. Graph Representation ---
        List<List<Edge>> graph = new ArrayList<>();
        for (int i = 0; i <= gNodes; i++) {
            graph.add(new ArrayList<>());
        }
        for (int i = 0; i < gFrom.size(); i++) {
            graph.get(gFrom.get(i)).add(new Edge(gTo.get(i), gWeight.get(i)));
            graph.get(gTo.get(i)).add(new Edge(gFrom.get(i), gWeight.get(i)));
        }

        // --- 2. Initialization ---
        long[][] dist = new long[gNodes + 1][gNodes + 1];
        for (long[] row : dist) {
            Arrays.fill(row, Long.MAX_VALUE);
        }

        PriorityQueue<State> pq = new PriorityQueue<>(Comparator.comparingLong(s -> s.cost));

        // --- 3. Set Starting State ---
        dist[A][A] = 0;
        pq.add(new State(0, A, A));

        // --- 4. Modified Dijkstra's Algorithm ---
        while (!pq.isEmpty()) {
            State currentState = pq.poll();
            long cost = currentState.cost;
            int currentCity = currentState.currentCity;
            int fuelCity = currentState.fuelCity;

            if (cost > dist[currentCity][fuelCity]) {
                continue;
            }

            // --- Action 1: Travel to Neighbors ---
            long currentFuelPrice = arr.get(fuelCity - 1);
            for (Edge edge : graph.get(currentCity)) {
                int neighbor = edge.to;
                int fuelNeeded = edge.weight;
                long newCost = cost + (long) fuelNeeded * currentFuelPrice;

                if (newCost < dist[neighbor][fuelCity]) {
                    dist[neighbor][fuelCity] = newCost;
                    pq.add(new State(newCost, neighbor, fuelCity));
                }
            }

            // --- Action 2: Switch Fuel Source (Refuel) ---
            if (arr.get(currentCity - 1) < currentFuelPrice) {
                int newFuelCity = currentCity;
                if (cost < dist[currentCity][newFuelCity]) {
                    dist[currentCity][newFuelCity] = cost;
                    pq.add(new State(cost, currentCity, newFuelCity));
                }
            }
        }

        // --- 5. Determine Final Answer ---
        long minFinalCost = Arrays.stream(dist[B]).min().orElse(Long.MAX_VALUE);

        return minFinalCost == Long.MAX_VALUE ? -1 : minFinalCost;
    }

    // --- Example Usage ---
    public static void main(String[] args) {
        int gNodes = 5;
        List<Integer> gFrom = Arrays.asList(4, 5, 4, 1, 3, 4, 4);
        List<Integer> gTo = Arrays.asList(1, 3, 5, 5, 1, 2, 3);
        List<Integer> gWeight = Arrays.asList(1, 1, 8, 1, 3, 9, 5);
        List<Integer> arr = Arrays.asList(9, 11, 3, 2, 10);
        int A = 3;
        int B = 2;

        long minCost = getMinCost(gNodes, gFrom, gTo, gWeight, arr, A, B);
        System.out.println("The minimum cost to travel from city " + A + " to city " + B + " is: " + minCost);

        // --- Another Test Case ---
        int gNodes2 = 3;
        List<Integer> gFrom2 = Arrays.asList(1, 2);
        List<Integer> gTo2 = Arrays.asList(2, 3);
        List<Integer> gWeight2 = Arrays.asList(10, 10);
        List<Integer> arr2 = Arrays.asList(10, 1, 10);
        int A2 = 1;
        int B2 = 3;

        long minCost2 = getMinCost(gNodes2, gFrom2, gTo2, gWeight2, arr2, A2, B2);
        System.out.println("The minimum cost to travel from city " + A2 + " to city " + B2 + " is: " + minCost2);
    }
}
