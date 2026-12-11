import heapq
from dataclasses import dataclass
from typing import TypeAlias, assert_never


def main():
    ranges = [(float("-inf"), float("inf"), 1)]
    with open("input.txt") as f:
        for line in f:
            ranges = process_line(line.strip(), ranges)

    print(get_count(ranges))


RangeAndCount: TypeAlias = tuple[int, int, int]


def get_count(ranges: list[RangeAndCount]) -> int:
    l = 0
    r = len(ranges)

    while l < r:
        m = (l + r) // 2
        if ranges[m][0] > 2026:
            r = m
            continue
        if ranges[m][1] < 2026:
            l = m + 1
            continue
        return ranges[m][2]

    raise Exception("Not found!")


@dataclass(frozen=True)
class Accumulate:
    n: int


@dataclass(frozen=True)
class Subtract:
    n: int


OperationType = Accumulate | Subtract


def update_range(l: int, h: int, type: OperationType) -> tuple[int, int]:
    match type:
        case Accumulate(n):
            l, h = sorted([l + n, h + n])
        case Subtract(n):
            l, h = sorted([n - l, n - h])
        case other:
            assert_never(other)
    return l, h


def process_line(line: str, ranges: list[RangeAndCount]) -> list[RangeAndCount]:
    instr = line.split()[2:]

    if instr[0] == "acc":
        type = Accumulate(int(instr[2]))
    else:
        type = Subtract(int(instr[0]))

    res = []
    if "if" not in instr:
        res = []
        for l, h, c in ranges:
            res.append((*update_range(l, h, type), c))

    if "<" in instr:
        n = int(instr[-1])
        for l, h, c in ranges:
            if l >= n:
                res.append((l, h, c))
            elif h < n:
                res.append((*update_range(l, h, type), c))
            else:
                res.append((*update_range(l, n - 1, type), c))
                res.append((n, h, c))

    if ">" in instr:
        n = int(instr[-1])
        for l, h, c in ranges:
            if h <= n:
                res.append((l, h, c))
            elif l > n:
                res.append((*update_range(l, h, type), c))
            else:
                res.append((l, n, c))
                res.append((*update_range(n + 1, h, type), c))

    return consolidate_ranges(res)


def intersection(range1: RangeAndCount, range2: RangeAndCount) -> list[RangeAndCount]:
    l1, h1, c1 = range1
    l2, h2, c2 = range2

    if h1 < l2:
        return [range1, range2]

    if l1 == l2 and h1 == h2:
        return [(l1, h1, c1 + c2)]

    if l1 == l2 and h1 < h2:
        return [(l1, h1, c1 + c2), (h1 + 1, h2, c2)]

    if l1 == l2:
        return [(l1, h2, c1 + c2), (h2 + 1, h1, c1)]

    if h2 < h1:
        return [(l1, l2 - 1, c1), (l2, h2, c1 + c2), (h2 + 1, h1, c1)]

    return [(l1, l2 - 1, c1), (l2, h1, c1 + c2), (h1 + 1, h2, c2)]


def add_range(res: list[RangeAndCount], range: RangeAndCount) -> list[RangeAndCount]:
    if not res:
        res.append(range)
        return

    to_update = []
    while res[-1][0] > range[0]:
        to_update.append(res)
        res.pop()

    to_update.append(res.pop())

    curr = range
    while to_update:
        values = intersection(*sorted([to_update.pop(), curr]))
        curr = values[-1]
        res.extend(values[:-1])

    res.append(curr)


def consolidate_ranges(ranges: list[RangeAndCount]) -> list[RangeAndCount]:
    heapq.heapify(ranges)
    res = []
    while ranges:
        add_range(res, heapq.heappop(ranges))
    return res


if __name__ == "__main__":
    main()
