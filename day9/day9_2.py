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
        self.left_blocked = (j == 0 or grid[i][j - 1] in (obstruction, ttl, ltb, vert))
        self.right_blocked = (j == len(grid[0]) - 1 or grid[i][j + 1] in (obstruction, ttr, rtb, vert))
        self.top_blocked = (i == 0 or grid[i - 1][j] in (obstruction, hor, ttr, ttl))
        self.bottom_blocked = (i == len(grid) - 1 or grid[i + 1][j] in (obstruction, hor, rtb, ltb))
        self.top_open = not self.top_blocked and grid[i - 1][j] != "."
        self.bottom_open = not self.bottom_blocked and grid[i + 1][j] != "."
        self.left_open = not self.left_blocked and grid[i][j - 1] != "."
        self.right_open = not self.right_blocked and grid[i][j + 1] != "."



def solve_cell(status: CellStatus) -> str | None:
    if status.left_blocked and status.right_blocked:
        return vert

    if status.top_blocked and status.bottom_blocked:
        return hor

    if status.top_blocked and status.left_blocked:
        return rtb

    if status.top_blocked and status.right_blocked:
        return ltb

    if status.bottom_blocked and status.left_blocked:
        return ttr

    if status.bottom_blocked and status.right_blocked:
        return ttl

    if status.top_open and status.bottom_open:
        return vert
    if status.top_open and status.left_open:
        return ttl
    if status.top_open and status.right_open:
        return ttr

    if status.bottom_open and status.right_open:
        return rtb
    if status.bottom_open and status.left_open:
        return ltb

    if status.right_open and status.left_open:
        return hor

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

    while solve_once(grid):
        pass



    print(calculate_cost(grid))



if __name__ == "__main__":
    main()
