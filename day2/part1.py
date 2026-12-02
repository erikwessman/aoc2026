def distance(s, start, end):
    if start == end:
        return len(s)
    elif end > start:
        return end - start
    else:
        return len(s) + (end - start)


def main():
    s = "roygbv"
    pos = 0
    instructions = []

    with open("day2/input.txt") as f:
        instructions = f.readline().strip('\n')

    total = 0

    for char in instructions:
        end = s.index(char)
        dist = distance(s, pos, end)

        pos = (pos + dist) % len(s)
        total += dist

    return total


if __name__ == "__main__":
    print(main())
