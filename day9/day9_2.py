import sys
from collections import deque

sys.setrecursionlimit(50000)

vert = "|"
hor = "-"
rtb = "F"
ltb = "7"
ttr = "L"
ttl = "J"
obstruction = "#"
damaged = "."


class CellStatus:
    def __init__(self, grid: list[list[str]], i: int, j: int):
        self.left_blocked = j == 0 or grid[i][j - 1] in (obstruction, ttl, ltb, vert)
        self.right_blocked = j == len(grid[0]) - 1 or grid[i][j + 1] in (
            obstruction,
            ttr,
            rtb,
            vert,
        )
        self.top_blocked = i == 0 or grid[i - 1][j] in (obstruction, hor, ttr, ttl)
        self.bottom_blocked = i == len(grid) - 1 or grid[i + 1][j] in (
            obstruction,
            hor,
            rtb,
            ltb,
        )
        self.top_open = not self.top_blocked and grid[i - 1][j] != "."
        self.bottom_open = not self.bottom_blocked and grid[i + 1][j] != "."
        self.left_open = not self.left_blocked and grid[i][j - 1] != "."
        self.right_open = not self.right_blocked and grid[i][j + 1] != "."


def get_candidates(status: CellStatus) -> list[str]:
    if (
        status.left_blocked
        + status.right_blocked
        + status.bottom_blocked
        + status.top_blocked
        > 2
    ):
        return []

    if status.left_open + status.right_open + status.bottom_open + status.top_open > 2:
        return []

    if status.left_blocked and status.right_blocked:
        return [vert]

    if status.top_blocked and status.bottom_blocked:
        return [hor]

    if status.top_blocked and status.left_blocked:
        return [rtb]

    if status.top_blocked and status.right_blocked:
        return [ltb]

    if status.bottom_blocked and status.left_blocked:
        return [ttr]

    if status.bottom_blocked and status.right_blocked:
        return [ttl]

    if status.top_open and status.bottom_open:
        return [vert]
    if status.top_open and status.left_open:
        return [ttl]
    if status.top_open and status.right_open:
        return [ttr]

    if status.bottom_open and status.right_open:
        return [rtb]
    if status.bottom_open and status.left_open:
        return [ltb]

    if status.right_open and status.left_open:
        return [hor]

    if status.top_open:
        candidates = [vert, ttl, ttr]
        if status.bottom_blocked:
            candidates.remove(vert)
        if status.left_blocked:
            candidates.remove(ttl)
        if status.right_blocked:
            candidates.remove(ttr)
        return candidates

    if status.bottom_open:
        candidates = [vert, rtb, ltb]
        if status.top_blocked:
            candidates.remove(vert)
        if status.right_blocked:
            candidates.remove(rtb)
        if status.left_blocked:
            candidates.remove(ltb)
        return candidates

    if status.left_open:
        candidates = [hor, ltb, ttl]
        if status.top_blocked:
            candidates.remove(ttl)
        if status.right_blocked:
            candidates.remove(hor)
        if status.bottom_blocked:
            candidates.remove(ltb)
        return candidates

    if status.right_open:
        candidates = [hor, ttr, rtb]
        if status.left_blocked:
            candidates.remove(hor)
        if status.top_blocked:
            candidates.remove(ttr)
        if status.bottom_blocked:
            candidates.remove(rtb)
        return candidates

    candidates = [vert, hor, rtb, ltb, ttr, ttl]
    if status.left_blocked:
        candidates.remove(hor)
        candidates.remove(ltb)
        candidates.remove(ttl)
    if status.right_blocked:
        candidates.remove(hor)
        candidates.remove(rtb)
        candidates.remove(ttr)
    if status.top_blocked:
        candidates.remove(vert)
        candidates.remove(ttr)
        candidates.remove(ttl)
    if status.bottom_blocked:
        candidates.remove(vert)
        candidates.remove(ltb)
        candidates.remove(rtb)
    return candidates


def solve_cell(status: CellStatus) -> str | None:
    candidates = get_candidates(status)
    if len(candidates) == 1:
        return candidates[0]

    return None


def solve_once(grid: list[list[str]]):
    changed = False
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] is not damaged:
                continue
            ans = solve_cell(CellStatus(grid, i, j))
            if ans:
                changed = True
                grid[i][j] = ans

    return changed


def deterministic_solve(grid: list[list[str]]):
    while solve_once(grid):
        pass


def next_cell(grid: list[list[str]], i: int, j: int) -> tuple[int, int]:
    if i == len(grid) - 1 and j == len(grid[i]) - 1:
        return -1, -1

    if j < len(grid[i]) - 1:
        return i, j + 1

    return i + 1, 0


def next_valid_cell(grid: list[list[str]], i: int, j: int) -> tuple[int, int]:
    while True:
        ni, nj = next_cell(grid, i, j)
        if ni == -1 or nj == -1:
            return ni, nj

        if grid[ni][nj] == damaged:
            return ni, nj
        i, j = ni, nj


def get_neighbours(grid: list[list[str]], i: int, j: int) -> list[tuple[int, int]]:
    if grid[i][j] == obstruction:
        return []
    if grid[i][j] == damaged:
        return []
    if grid[i][j] == vert:
        return [(i - 1, j), (i + 1, j)]
    if grid[i][j] == hor:
        return [(i, j - 1), (i, j + 1)]
    if grid[i][j] == rtb:
        return [(i, j + 1), (i + 1, j)]
    if grid[i][j] == ltb:
        return [(i, j - 1), (i + 1, j)]
    if grid[i][j] == ttr:
        return [(i, j + 1), (i - 1, j)]
    if grid[i][j] == ttl:
        return [(i, j - 1), (i - 1, j)]


def is_connected(grid):
    count = 0
    seen = set()

    q = deque()
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] != obstruction:
                q.append((i, j))
                seen.add((i, j))
                count += 1
                break
        if q:
            break

    total = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == obstruction:
                continue
            assert grid[i][j] != damaged
            total += 1

    while q:
        i, j = q.popleft()
        neighbours = get_neighbours(grid, i, j)
        if not neighbours:
            return False
        for neighbour in neighbours:
            if neighbour in seen:
                continue
            seen.add(neighbour)
            q.append(neighbour)
            count += 1

    return count == total


def has_loop(grid):
    seen = set()
    for I in range(len(grid)):
        for J in range(len(grid)):
            if (I, J) in seen:
                continue
            if grid[I][J] in (damaged, obstruction):
                continue
            seen.add((I, J))
            q = deque([(I, J, None, None)])
            while q:
                i, j, pi, pj = q.popleft()
                for ni, nj in get_neighbours(grid, i, j):
                    if grid[ni][nj] in (damaged, obstruction):
                        continue
                    if (ni, nj) == (pi, pj):
                        continue
                    if (ni, nj) in seen:
                        return True
                    seen.add((ni, nj))
                    q.append((ni, nj, i, j))

    return False


def copy_grid(grid: list[list[str]]) -> list[list[str]]:
    copied = [["."] * len(grid[0]) for _ in range(len(grid))]
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            copied[i][j] = grid[i][j]

    return copied


def below_cell_is_valid(grid: list[list[str]], i, j) -> bool:
    return not (
        i < len(grid) - 1
        and grid[i + 1][j] == damaged
        and len(get_candidates(CellStatus(grid, i + 1, j))) == 0
    )


def solve_grid(grid: list[list[str]], i: int, j: int):
    if i < 0 or j < 0:
        return is_connected(grid)

    candidates = get_candidates(CellStatus(grid, i, j))
    if not candidates:
        return False

    for candidate in candidates:
        grid[i][j] = candidate
        ni, nj = next_valid_cell(grid, i, j)
        if grid[i][j] == ttl and has_loop(grid) and not (ni == -1 and nj == -1):
            continue
        if not below_cell_is_valid(grid, i, j):
            continue
        if solve_grid(grid, ni, nj):
            return True

    grid[i][j] = damaged
    return False


BASE_COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    "#": 0,
    ".": 0,
}


def calculate_cost(grid: list[list[str]]) -> int:
    cost = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            factor = i + 1000 * j + 1
            cost += BASE_COST[grid[i][j]] * factor

    return cost


def print_grid(grid):
    for row in grid:
        print("".join(row))
    print()


def main():
    grid = []
    with open("input.txt") as f:
        for line in f:
            grid.append(list(line.strip()))

    deterministic_solve(grid)

    assert solve_grid(grid, *next_valid_cell(grid, 0, -1))

    print(calculate_cost(grid))


if __name__ == "__main__":
    main()
