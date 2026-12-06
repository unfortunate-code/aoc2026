from collections import deque


def main():
    with open("input.txt") as f:
        instructions = f.read().split()
    print(bfs(instructions))


def calc(curr: int, ins: str) -> int:
    ins = ins[1:-1]

    if ins[0] == "*":
        return curr * int(ins[1:])

    if ins[0] == "/":
        return curr // int(ins[1:])

    if "->" in ins:
        A, B = ins.split("->")
        return int(str(curr).replace(A, B))

    if ins == "oct":
        return int(oct(curr)[2:])

    if ins == "bksp":
        return curr // 10

    return curr * 10 + int(ins)


def bfs(instructions: list[str]) -> int:
    q = deque([0])
    ans = set()

    while q:
        curr = q.popleft()
        for ins in instructions:
            res = calc(curr, ins)
            if res // 10000 or res in ans:
                continue
            ans.add(res)
            q.append(res)

    return sum(ans)


if __name__ == "__main__":
    main()
