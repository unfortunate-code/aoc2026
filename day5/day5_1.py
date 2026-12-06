def main():
    with open("input.txt") as f:
        instructions = f.read().split()

    ans = set()
    dfs(0, instructions, 3, ans)

    print(sum(ans))


def octal(n):
    ans = 0
    f = 1
    while n:
        ans += f * (n % 8)
        n //= 8
        f *= 10

    return ans


def replace(n, i, j):
    if n == 0 and i == 0:
        return j
    ans = 0
    f = 1
    while n:
        last = n % 10
        if last == i:
            last = j
        ans += f * last
        n //= 10
        f *= 10
    return ans

def calc(curr, ins):
    ins = ins[1:-1]

    if ins[0] == "*":
        return curr * int(ins[1:])

    if ins[0] == "/":
        return curr // int(ins[1:])

    if "->" in ins:
        A, B = ins.split("->")
        return replace(curr, int(A), int(B))

    if ins == "oct":
        return octal(curr)

    if ins == "bksp":
        return curr // 10

    return curr * 10 + int(ins)



def dfs(curr: int, instructions: list[str], remaining: int, ans: list[int]):
    ans.add(curr)
    if remaining == 0:
        return
    for ins in instructions:
        dfs(calc(curr, ins), instructions, remaining - 1, ans)




if __name__ == "__main__":
    main()
