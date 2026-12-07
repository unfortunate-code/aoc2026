from collections import defaultdict
from dataclasses import dataclass


@dataclass
class Between:
    F: str
    S: str


@dataclass
class Location:
    x: int
    y: int


@dataclass
class Diff:
    src: str
    x: int
    y: int


def parse_line(line):
    if "at" in line:
        A = line.split()[0]
        X, Y = line.split()[-1].split(",")
        return A, Location(int(X), int(Y))

    if "from" in line:
        A = line.split()[0]
        src = line.split()[-1]
        X,Y = line.split()[2].split(",")
        return A, Diff(src, int(X), int(Y))

    if "between" in line:
        A, _, _, F, _, S = line.split()
        return A, Between(F, S)

def main():
    instructions = {}
    graph = defaultdict(set)
    with open("input.txt") as f:
        for line in f:
            A, instruction = parse_line(line)
            instructions[A] = instruction
            match instruction:
                case Location():
                    continue
                case Diff(src=src):
                    graph[A].add(src)
                case Between(F, S):
                    graph[A] |= {F, S}

    dfs("SHOVEL", graph, instructions)

    s = instructions["SHOVEL"]

    print(s.x, s.y)



def dfs(node, graph, instructions):
    for dependency in graph[node]:
        dfs(dependency, graph, instructions)

    match instructions[node]:
        case Location():
            return
        case Diff(src=src, x=x, y=y):
            l = instructions[src]
            assert isinstance(l, Location)
            instructions[node] = Location(l.x + x, l.y + y)
        case Between(F, S):
            lf = instructions[F]
            ls = instructions[S]
            assert isinstance(lf, Location)
            assert isinstance(ls, Location)
            instructions[node] = Location((lf.x + ls.x) / 2, (lf.y + ls.y) / 2)


if __name__ == "__main__":
    main()
