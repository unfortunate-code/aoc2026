
def process_line(acc: int, line: str) -> int:
    instr = line.split()[2:]
    if instr[0] == "acc":
        res = acc + int(instr[2])
    else:
        res = int(instr[0]) - acc

    if "if" not in instr:
        return res

    if ">" in instr and acc > int(instr[-1]):
        return res

    if "<" in instr and acc < int(instr[-1]):
        return res

    return acc

def main():
    acc = 2026
    with open("input.txt") as f:
        for line in f:
            acc = process_line(acc, line.strip())

    print(acc)

if __name__ == "__main__":
    main()
