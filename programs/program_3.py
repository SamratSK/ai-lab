def depth_limited(graph, node, goal, remaining, path):
    if node == goal:
        return path
    if remaining == 0:
        return None

    for child in graph.get(node, ()):
        if child not in path:
            result = depth_limited(
                graph, child, goal, remaining - 1, path + [child]
            )
            if result is not None:
                return result
    return None


def iterative_deepening(graph, start, goal):
    vertices = set(graph) | {start, goal}
    for children in graph.values():
        vertices.update(children)

    for limit in range(len(vertices)):
        path = depth_limited(graph, start, goal, limit, [start])
        print(f"Depth {limit}: {'found' if path else 'not found'}")
        if path is not None:
            return path
    return None


graph = {
    "A": ["B", "C"], "B": ["D"], "C": ["F"],
    "D": ["A", "E"], "E": ["G"], "F": ["G"],
}
path = iterative_deepening(graph, "A", "G")
print("Path:", " -> ".join(path) if path else "Unreachable")
