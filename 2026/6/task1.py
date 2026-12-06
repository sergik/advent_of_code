from collections import deque
from pathlib import Path

input_path = Path(__file__).resolve().parent / "input1.txt"


def add_connection(graph, from_n, to_n):
    if from_n not in graph:
        graph[from_n] = set()
    graph[from_n].add(to_n)


def connect_nodes(graph, node1, node2):
    add_connection(graph, node1, node2)
    add_connection(graph, node2, node1)


def bfs(graph, start_node):
    q = deque([(start_node, 0)])
    nodes_ranq = {}
    visited = set()
    while q:
        node, ranq = q.popleft()
        if node in visited:
            continue
        visited.add(node)
        if node not in nodes_ranq:
            nodes_ranq[node] = ranq
        next_n = graph[node]

        for n in next_n:
            q.append((n, ranq + 1))

    return nodes_ranq


def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    graph = {}

    for line in lines:
        node, _, connections = line.partition("-")
        connections = connections.split(",")

        for connection in connections:
            connect_nodes(graph, connection, node)

    corners = set()
    for node in graph:
        if len(graph[node]) == 2:
            corners.add(node)

    print(corners)
    corner_traversing = [bfs(graph, c) for c in corners]

    first = corner_traversing[0]

    not_mached = set()
    for i in range(1, len(corner_traversing)):
        other = corner_traversing[i]

        for k in first:
            if first[k] != other[k]:
                not_mached.add(k)

    for k in first:
        if k not in not_mached:
            print(k)


main()
