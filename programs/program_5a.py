from heapq import heappop, heappush
from math import inf


def astar(graph, heuristic, start, goal):
    best = {start: 0}
    parent = {start: None}
    pending = [(heuristic[start], 0, start)]
    while pending:
        _, cost, node = heappop(pending)
        if cost != best[node]:
            continue
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1], cost

        for neighbor, weight in graph.get(node, ()):
            new_cost = cost + weight
            if new_cost < best.get(neighbor, inf):
                best[neighbor] = new_cost
                parent[neighbor] = node
                priority = new_cost + heuristic[neighbor]
                heappush(pending, (priority, new_cost, neighbor))
    return [], inf


graph = {"S": [("A", 2), ("B", 5)], "A": [("B", 1), ("G", 8)],
         "B": [("G", 3)]}
heuristic = {"S": 5, "A": 4, "B": 2, "G": 0}
route, cost = astar(graph, heuristic, "S", "G")
print("Route:", " -> ".join(route))
print("Cost:", cost)
