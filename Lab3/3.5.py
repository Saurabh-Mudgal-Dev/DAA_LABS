'''
MST using Prim's algorithm
'''

import heapq

def primMST(n, edges):
    # Build adjacency list
    graph = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))

    visited = [False] * (n + 1)
    pq = []

    visited[1] = True

    for v, w in graph[1]:
        heapq.heappush(pq, (w, 1, v))

    mstEdges = []
    totalCost = 0

    while pq and len(mstEdges) < n - 1:
        w, u, v = heapq.heappop(pq)

        if visited[v]:
            continue

        visited[v] = True
        mstEdges.append((u, v, w))
        totalCost += w

        for nxt, wt in graph[v]:
            if not visited[nxt]:
                heapq.heappush(pq, (wt, v, nxt))

    mstPossible = (len(mstEdges) == n - 1)

    return mstEdges, totalCost, mstPossible