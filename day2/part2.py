from collections import Counter


def rearrange(s):
    maxed_string = "rvbgyo"
    count = Counter(s)
    new_string = ""
    for char in maxed_string:
        if char in count:
            new_string += char * count[char]
    return new_string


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

    instructions = rearrange(instructions)

    total = 0

    for char in instructions:
        end = s.index(char)
        dist = distance(s, pos, end)

        pos = (pos + dist) % len(s)
        total += dist

    return total


if __name__ == "__main__":
    print(main())
