from itertools import cycle

input = open("input.txt").read()
lines = input.strip().split()


def try_apply(line, pattern):
    if not pattern:
        return False

    cycled = cycle(pattern)

    for ch in line:
        pattern_char = next(cycled)
        if pattern_char == ch or ch == "?":
            continue
        return False

    return True


def consume(line, pattern="", at=0):
    if at == len(line) - 1:
        if try_apply(line, pattern):
            return pattern
        else:
            return line

    if try_apply(line, pattern):
        return pattern
    else:
        if line[at] == "?":
            letters = set(line) - {"?"}
            return min(
                (
                    consume(line, pattern + candidate, at + 1)
                    for candidate in (letters or {"r"})
                ),
                key=len,
            )
        return consume(line, pattern + line[at], at + 1)


def shortest(line):
    filler = next(iter(set(line) - {"?"}), "r")
    for n in range(1, len(line) + 1):
        pattern = []
        for r in range(n):
            letters = set(line[r::n]) - {"?"}
            if len(letters) > 1:
                break
            pattern.append(letters.pop() if letters else filler)
        else:
            return "".join(pattern)


print("Part1:", sum(len(consume(line)) for line in lines))
print("Part2:", len(shortest("".join(lines))))
