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
            for k in range(1, len(grid) - max(i, j)):
                if grid[i][j + k] != "#" or grid[i + k][j] != "#" or grid[i + k][j + k] != "#":
                    continue
                count += 1

    print(count)

if __name__ == "__main__":
    main()
