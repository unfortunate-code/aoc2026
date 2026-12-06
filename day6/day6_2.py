import json
from collections import defaultdict, deque

grid = [[None] * 41 for _ in range(41)]
C = "1196"
TL = "231"
TR = "1066"
BL = "1491"
BR = "431"
grid[20][20] = C
grid[0][0] = TL
grid[0][40] = TR
grid[40][0] = BL
grid[40][40] = BR


def main():
    graph = defaultdict(set)
    with open("input.txt") as f:
        for line in f.read().splitlines():
            u, V = line.split("-")
            V_ = V.split(",")
            for v in V_:
                graph[u].add(v)
                graph[v].add(u)

    d = distances(graph)

    populate_grid(graph, d)

    for i in range(41):
        for j in range(41):
            if grid[i][j] == "1":
                print("1", i, j)
            if grid[i][j] == "2":
                print("2", i, j)
            if grid[i][j] == "3":
                print("3", i, j)
            if grid[i][j] == "2026":
                print("2026", i, j)


def corners(graph):
    # ['231', '431', '1066', '1491']
    return [k for k, v in graph.items() if len(v) == 2]


def direction(u, v, d):
    u_d = {corner: dist[u] for corner, dist in d.items()}
    v_d = {corner: dist[v] for corner, dist in d.items()}

    if u_d[TL] < v_d[TL] and u_d[TR] < v_d[TR]:
        return (1, 0)

    if u_d[TL] > v_d[TL] and u_d[TR] > v_d[TR]:
        return (-1, 0)

    if u_d[TL] < v_d[TL] and u_d[BL] < v_d[BL]:
        return (0, 1)

    return (0, -1)


def populate_grid(graph, d):
    q = deque([(C, 20, 20)])
    seen = {C}

    while q:
        u, x, y = q.popleft()
        for v in graph[u]:
            if v in seen:
                continue
            seen.add(v)
            i, j = direction(u, v, d)
            x_, y_ = x + i, y + j
            grid[x_][y_] = v
            q.append((v, x_, y_))


def distances(graph):
    d = {}
    for corner in [TL, TR, BL, BR]:
        d[corner] = distances_(corner, graph)
    return d


def distances_(s, graph):
    q = deque([(s, 0)])
    d = {s: 0}

    seen = {s}
    while q:
        u, l = q.popleft()
        for v in graph[u]:
            if v in seen:
                continue
            seen.add(v)
            d[v] = l + 1
            q.append((v, l + 1))

    return d


if __name__ == "__main__":
    main()
