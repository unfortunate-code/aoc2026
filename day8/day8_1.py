def main():
    with open("input.txt") as f:
        seed = f.readline().split()[1]
        start = int(f.readline().split()[2])
        length = int(f.readline().split()[2])


    phrase = list(seed)
    step = 1
    while len(phrase) < start + length - 1:
        for i in range(2 * step - 2, step - 2, -1):
            phrase.append(phrase[i])
        step += 1
    print("".join(phrase[start - 1: start + length - 1]))

if __name__ == "__main__":
    main()
