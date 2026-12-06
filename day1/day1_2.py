def main():
    count = {}
    with open("input.txt") as f:
        for item in f:
            count.setdefault(item.strip(), 0)
            count[item.strip()] += 1

    a1, a2, a3 = None, None, None
    c1, c2, c3 = float('inf'), float('inf'), float('inf')

    for a, c in count.items():
        if c <= c1:
            a1, a2, a3 = a, a1, a2
            c1, c2, c3 = c, c1, c2
            continue
        if c <= c2:
            a2, a3 = a, a2
            c2, c3 = c, c2
            continue
        if c <= c3:
            a3 = a
            c3 = c

    print(int(a1) * int(a2) * int(a3))

if __name__ == "__main__":
    main()
