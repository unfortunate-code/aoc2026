def main():
    with open("input.txt") as f:
        s = f.read().strip()

    L = {k: i for i, k in enumerate("roygbv")}

    ans = 0
    prev = "r"
    for c in s:
        curr = L[c] - L[prev]
        if curr <= 0:
            curr += 6
        prev = c
        ans += curr

    print(ans)


if __name__ == "__main__":
    main()
