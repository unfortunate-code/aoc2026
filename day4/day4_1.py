def main():
    count = 0
    with open("input.txt") as f:
        for line in f:
            curr = smallest(line.strip())
            count += curr

    print(count)


def matches(sub: str, line: str) -> bool:
    m = len(sub)
    n = len(line)
    s = list(sub)

    for i in range(n):
        j = i % m
        if s[j] == "?":
            s[j] = line[i]
        if line[i] == "?":
            continue
        if s[j] != line[i]:
            return False

    return True


def smallest(line: str) -> int:
    n = len(line)

    for i in range(1, n):
        if matches(line[:i], line):
            return i

    return n


if __name__ == "__main__":
    main()
