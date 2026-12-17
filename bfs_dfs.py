"""
PART (ii): PROGRAM
Implementation of Breadth-First Search (BFS) and Depth-First Search (DFS)
"""

from collections import deque


def bfs(graph, start):
    """Breadth-first traversal. Returns nodes in visiting order."""
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()          # dequeue from the front
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)  # enqueue at the back
    return order


def dfs_recursive(graph, node, visited=None, order=None):
    """Depth-first traversal using recursion."""
    if visited is None:
        visited, order = set(), []
    visited.add(node)
    order.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited, order)
    return order


def dfs_iterative(graph, start):
    """Depth-first traversal using an explicit stack."""
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()               # take from the top
        if node not in visited:
            visited.add(node)
            order.append(node)
            # reversed so neighbours are visited in listed order
            for neighbour in reversed(graph[node]):
                if neighbour not in visited:
                    stack.append(neighbour)
    return order


if __name__ == "__main__":
    #        A
    #       / \
    #      B   C
    #     / \   \
    #    D   E---F
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    print("Graph:", graph)
    print("BFS from A:           ", " -> ".join(bfs(graph, "A")))
    print("DFS (recursive) from A:", " -> ".join(dfs_recursive(graph, "A")))
    print("DFS (iterative) from A:", " -> ".join(dfs_iterative(graph, "A")))
