'''
Execution time and complexity analysis of graph algorithms
'''

def complexityAnalysis(cases):
    result = []

    for V, E, negativeEdges in cases:
        # Space calculations
        matrixSpace = V * V
        listSpace = V + 2 * E

        # Operation counts
        dijkstraCount = V * V + E
        bellmanFordCount = V * E
        primCount = V * E

        # Graph type
        maxEdges = V * (V - 1) // 2
        if E <= maxEdges / 2:
            graphType = "Sparse"
        else:
            graphType = "Dense"

        # Recommended shortest path algorithm
        if negativeEdges == "Yes":
            shortestPathChoice = "Bellman-Ford"
        else:
            shortestPathChoice = "Dijkstra"

        # Recommended representation
        if graphType == "Sparse":
            representationChoice = "AdjacencyList"
        else:
            representationChoice = "AdjacencyMatrix"

        result.append((
            V,
            E,
            negativeEdges,
            graphType,
            matrixSpace,
            listSpace,
            dijkstraCount,
            bellmanFordCount,
            primCount,
            shortestPathChoice,
            representationChoice
        ))

    return result