def main():
    grid = []
    with open("input.txt") as f:
        for line in f:
            grid.append(line.strip())


    count = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] != "#":
                continue
            for k in range(1, len(grid) - i):
                for l in range(k):
                    m = k - l
                    if j + m >= len(grid):
                        continue
                    if j - l < 0:
                        continue
                    if grid[i + l][j + m] != "#" or grid[i + k][j + m - l] != "#" or grid[i + m][j - l] != "#":
                        continue
                    count += 1

    print(count)

if __name__ == "__main__":
    main()
