from collections import defaultdict, deque


def main():
    graph = defaultdict(set)
    with open("input.txt") as f:
        for line in f.read().splitlines():
            u, V = line.split("-")
            V_ = V.split(",")
            for v in V_:
                graph[u].add(v)
                graph[v].add(u)


    center = None
    radius = float('inf')

    for u in graph:
        r = bfs(u, graph)
        if r < radius:
            radius = r
            center = u

    print(center)


def bfs(s, graph):
    q = deque([(s, 0)])
    r = 0

    seen = {s}
    while q:
        u, l = q.popleft()
        r = max(l, r)
        for v in graph[u]:
            if v in seen:
                continue
            seen.add(v)
            q.append((v, l + 1))

    return r



if __name__ == "__main__":
    main()
