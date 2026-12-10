from collections import deque


def main():
    grids = []
    with open("input.txt") as f:
        curr = []
        for line in f:
            if not line.strip():
                if not curr:
                    continue
                grids.append(curr)
                curr = []
                continue
            curr.append(line.strip())
        if curr:
            grids.append(curr)

    ans = 1
    for grid in grids:
        ans *= solve_grid(grid)

    print(ans)


def solve_robot(grid: list[str], robot: tuple[int, int]) -> int:
    q = deque([(*robot, 0)])
    seen = {robot}

    while q:
        i, j, l = q.popleft()
        for x, y in [(0, 1), (-1, 0), (1, 0), (0, -1)]:
            ni, nj = i + x, j + y
            if grid[ni][nj] == "#":
                continue
            if (ni, nj) in seen:
                continue
            seen.add((ni, nj))
            if grid[ni][nj] == "S":
                return l + 1
            q.append((ni, nj, l + 1))

    raise Exception("No path found!")


def solve_grid(grid: list[str]) -> int:
    robots = []
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "@":
                robots.append((i, j))

    ans = 0
    for robot in robots:
        ans += solve_robot(grid, robot)

    return ans


if __name__ == "__main__":
    main()
