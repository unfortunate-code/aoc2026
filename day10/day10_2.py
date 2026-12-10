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


Positions: TypeAlias = list[tuple[int, int]]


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
        candidates.append(candidate)
    return candidates



def cells_of_type(grid: list[str], type: str) -> list[tuple[int, int]]:
    cells = []
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == type:
                cells.append((i, j))

    return cells


DistanceFromGoalPerRobot = dict[tuple[int, int], dict[tuple[int, int], int]]


def walk_from_goal(goal: tuple[int, int], grid: list[str], robots: list[tuple[int, int]]) -> DistanceFromGoalPerRobot:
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

    return {robot: distances}




def distance_from_goal(robots: Positions, grid: list[str]) -> DistanceFromGoalPerRobot:
    goals = cells_of_type(grid, "S")

    distances_per_robot = {}
    for goal in goals:
        distances_per_robot |= walk_from_goal(goal, grid, robots)

    return distances_per_robot



def total_distance(move: Positions, level: int, robots: Positions, distances_per_robot: DistanceFromGoalPerRobot) -> int:
    res = 0
    for i, robot in enumerate(robots):
        res = max(distances_per_robot[robot][move[i]], res)
    return res + level


def solve_grid(grid: list[str]) -> int:
    robots = cells_of_type(grid, "@")

    distances_per_robot = distance_from_goal(robots, grid)
    key = lambda move, l: total_distance(move, l, robots, distances_per_robot)
    q = [(key(robots, 0), robots, 0)]
    seen = set()

    while q:
        _, positions, l = heapq.heappop(q)
        if is_goal(grid, positions):
            return l
        if tuple(positions) in seen:
            continue
        seen.add(tuple(positions))

        for move in candidate_moves(grid, positions):
            if tuple(move) in seen:
                continue
            heapq.heappush(q, (key(move, l + 1), move, l + 1))

    raise Exception("Not found")


if __name__ == "__main__":
    main()
