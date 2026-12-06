import math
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
            connect_nodes(graph, int(connection), int(node))

    n = math.isqrt(len(graph))
    corners = []
    for node in graph:
        if len(graph[node]) == 2:
            corners.append(node)

    corner_traversing = [bfs(graph, c) for c in corners]

    A = corners[0]
    dA = bfs(graph, A)

    B = next(c for c in corners if dA[c] == n - 1)

    dB = bfs(graph, B)

    print(A, B)

    pos = {
        v: ((dA[v] + dB[v] - (n - 1)) // 2, (dA[v] - dB[v] + (n - 1)) // 2)
        for v in graph
    }

    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    target = 2026

    rotations = [
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    ]

    for f in rotations:
        fx, fy = f(*pos[1])
        dx, dy = anchors[1][0] - fx, anchors[1][1] - fy
        if all((f(*pos[k])[0] + dx, f(*pos[k])[1] + dy) == anchors[k] for k in anchors):
            tx, ty = f(*pos[target])
            print(tx + dx, ty + dy)
            break


main()
