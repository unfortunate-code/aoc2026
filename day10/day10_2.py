import heapq
from collections import deque
from typing import TypeAlias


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


Positions: TypeAlias = tuple[tuple[int, int]]


def is_goal(grid: list[str], positions: Positions) -> bool:
    for i, j in positions:
        if grid[i][j] != "S":
            return False

    return True


def candidate_moves(grid: list[str], positions: Positions) -> list[Positions]:
    candidates = []
    for x, y in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        candidate = []
        for i, j in positions:
            ni, nj = i + x, j + y
            if grid[ni][nj] == "#":
                candidate.append((i, j))
            else:
                candidate.append((ni, nj))
        if candidate == positions:
            continue
        candidates.append(tuple(candidate))
    return candidates



def cells_of_type(grid: list[str], type: str) -> tuple[tuple[int, int]]:
    cells = []
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == type:
                cells.append((i, j))

    return tuple(cells)


def walk_from_goal(goal: tuple[int, int], grid: list[str], robots: list[tuple[int, int]]) -> tuple[tuple[int, int], dict[tuple[int, int], int]]:
    q = deque([goal])
    distances = {goal: 0}
    robot = None

    while q:
        i, j = q.popleft()
        l = distances[(i, j)]
        if (i, j) in robots:
            robot = (i, j)
        for x, y in [(0, 1), (-1, 0), (1, 0), (0, -1)]:
            ni, nj = i + x, j + y
            if grid[ni][nj] == "#":
                continue
            if (ni, nj) in distances:
                continue
            distances[(ni, nj)] = l + 1
            q.append((ni, nj))

    return robot, distances

DistanceFromGoalPerRobot: TypeAlias = list[dict[tuple[int, int], int]]

def distance_from_goal(robots: Positions, grid: list[str]) -> DistanceFromGoalPerRobot:
    goals = cells_of_type(grid, "S")

    distances_per_robot = [None] * len(robots)
    robot_to_index = {robot: i for i, robot in enumerate(robots)}
    for goal in goals:
        robot, distances = walk_from_goal(goal, grid, robots)
        distances_per_robot[robot_to_index[robot]] = distances

    return distances_per_robot



def total_distance(move: Positions, level: int, distances_per_robot: DistanceFromGoalPerRobot) -> int:
    res = 0
    for i, m in enumerate(move):
        res = max(distances_per_robot[i][m], res)
    return res + level


def solve_grid(grid: list[str]) -> int:
    robots = cells_of_type(grid, "@")

    distances_per_robot = distance_from_goal(robots, grid)
    key = lambda move, l: total_distance(move, l, distances_per_robot)
    q = [(key(robots, 0), 0, robots)]
    seen = set()

    while q:
        _, l, positions = heapq.heappop(q)
        if is_goal(grid, positions):
            return l
        if positions in seen:
            continue
        seen.add(positions)

        for move in candidate_moves(grid, positions):
            if move in seen:
                continue
            heapq.heappush(q, (key(move, l + 1), l + 1, move))

    raise Exception("Not found")


if __name__ == "__main__":
    main()
