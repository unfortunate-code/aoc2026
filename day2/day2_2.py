def main():
    r, o, y, g, b, v = [0] * 6
    with open("input.txt") as f:
        s = f.read().strip()

    L = {k: i for i, k in enumerate("roygbv")}

    for c in s:
        if c == "r":
            r += 1
        if c == "o":
            o += 1
        if c == "y":
            y += 1
        if c == "g":
            g += 1
        if c == "b":
            b += 1
        if c == "v":
            v += 1

    ans = 0
    prev = "r"
    if r:
        ans += 6 * r
    if v:
        diff = L["v"] - L[prev]
        if diff <= 0:
            diff += 6
        ans += diff
        ans += 6 * (v - 1)
        prev = "v"
    if b:
        diff = L["b"] - L[prev]
        if diff <= 0:
            diff += 6
        ans += diff
        ans += 6 *(b - 1)
        prev = "b"

    if g:
        diff = L["g"] - L[prev]
        if diff <= 0:
            diff += 6
        ans += diff
        ans += 6 * (g - 1)
        prev = "g"


    if y:
        diff = L["y"] - L[prev]
        if diff <= 0:
            diff += 6
        ans += diff
        ans += 6 * (y - 1)
        prev = "y"

    if o:
        diff = L["o"] - L[prev]
        if diff <= 0:
            diff += 6
        ans += diff
        ans += 6 * (o - 1)

    print(ans)



if __name__ == "__main__":
    main()
