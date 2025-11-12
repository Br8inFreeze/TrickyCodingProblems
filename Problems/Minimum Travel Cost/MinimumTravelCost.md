# **Hackerland Fuel Problem**

## **Problem Description**

The country of Hackerland is depicted as a graph with g\_nodes cities, numbered from 1 to g\_nodes. These cities are interconnected by g\_edges bidirectional roads, where the *i*th road connects city g\_from\[i\] to city g\_to\[i\], and the fuel required to travel this road is g\_weight\[i\] units.  
Vehicles in Hackerland have unlimited fuel capacity, and the cost of one unit of fuel in the *i*th city is given by arr\[i\]. Any amount of fuel can be purchased in any city.  
Given two cities, A and B (1 ≤ A, B ≤ g\_nodes), your task is to determine the minimum cost to travel from city A to city B. If travel between these cities is impossible, you should return \-1.

## **Example**

Consider the following setup:

* g\_nodes \= 5  
* g\_from \= \[4, 5, 4, 1, 3, 4, 4\]  
* g\_to \= \[1, 3, 5, 5, 1, 2, 3\]  
* g\_weight \= \[1, 1, 8, 1, 3, 9, 5\]  
* arr \= \[9, 11, 3, 2, 10\]  
* A \= 3  
* B \= 2

One optimal path is **3 → 5 → 1 → 4 → 2**.

* The travel from 3 to 5 requires 1 unit of fuel.  
* The travel from 5 to 1 requires 1 unit of fuel.  
* The travel from 1 to 4 requires 1 unit of fuel.  
  Total fuel needed before reaching city 4 is 3 units. We can buy these 3 units at city 3 for a cost of 3 \* arr\[2\] \= 3 \* 3 \= 9\.  
* The travel from 4 to 2 requires 9 units of fuel. We can buy these 9 units at city 4 for a cost of 9 \* arr\[3\] \= 9 \* 2 \= 18\.

The total cost for this path is 9 \+ 18 \= 27\.

## **Function Description**

Complete the function getMinCost with the following parameters:

* int g\_nodes: The number of cities.  
* int g\_from\[g\_edges\]: One endpoint of each road.  
* int g\_to\[g\_edges\]: The other endpoint of each road.  
* int g\_weight\[g\_edges\]: The weight (fuel required) for each road.  
* int arr\[g\_nodes\]: The cost of one unit of fuel in each city.  
* int A: The starting city.  
* int B: The destination city.

### **Returns**

* long int: The minimum cost to travel from city A to city B, or \-1 if it is impossible.