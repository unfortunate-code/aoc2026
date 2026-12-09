import math

with open("input.txt") as f:
    seed = f.readline().split()[1]
    start = int(f.readline().split()[2]) + 100000000000000
    length = int(f.readline().split()[2])

def get_step(i: int) -> int:
    # n * (n + 1) / 2 >= i - len(seed) + 1
    # C = 2 * (i - len(seed) + 1)
    # n ^ 2 + n - C >= 0
    # n >= (-1 + sqrt(1 + 4C)) / 2
    # n = ceil((sqrt(1 + 4C) - 1) / 2)
    C = 2 * (i - len(seed) + 1)
    return math.ceil((math.sqrt(1 + 4 * C) - 1) / 2)



def dfs(i: int) -> str:
    if i < len(seed):
        return seed[i]

    step = get_step(i)
    step_end = (step * (step + 1)) // 2 + len(seed)
    index_from_step = step_end - i - 1
    return dfs(step + index_from_step - 1)



def main():
    result = []
    for i in range(length):
        result.append(dfs(start + i - 1))

    print("".join(result))


if __name__ == "__main__":
    main()
