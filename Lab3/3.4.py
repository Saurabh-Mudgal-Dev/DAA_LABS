'''
Bellman-Ford shortest path algorithm
'''

def bellmanFord(n, edges, source):
    INF = float('inf')

    dist = [INF] * (n + 1)
    parent = [-1] * (n + 1)

    dist[source] = 0

    # Relax all edges exactly n-1 times
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u

    # Check for reachable negative weight cycle
    negativeCycle = False
    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            negativeCycle = True
            break

    # Path reconstruction
    paths = [None] * (n + 1)

    if not negativeCycle:
        for i in range(1, n + 1):
            if dist[i] == INF:
                paths[i] = None
            else:
                path = []
                cur = i
                while cur != -1:
                    path.append(cur)
                    cur = parent[cur]
                paths[i] = path[::-1]

    return dist, parent, negativeCycle, paths