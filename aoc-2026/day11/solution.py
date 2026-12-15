input = open("input.txt").read()

instructions = input.strip().split("\n")


def split(_range, instruction):
    a, b = _range

    if ">" in instruction:
        limit = int(instruction[-1])
        if limit >= b:
            applied = None
            non_applied = _range
        elif limit < a:
            applied = _range
            non_applied = None
        else:
            applied = (limit + 1, b)
            non_applied = (a, limit)
    elif "<" in instruction:
        limit = int(instruction[-1])
        if limit <= a:
            applied = None
            non_applied = _range
        elif limit > b:
            applied = _range
            non_applied = None
        else:
            applied = (a, limit - 1)
            non_applied = (limit, b)
    else:
        applied = _range
        non_applied = None

    return applied, non_applied


def apply_ranged(_range, instruction):
    applied, non_applied = split(_range, instruction)
    new_ranges = []
    if non_applied:
        new_ranges.append(non_applied)
    if "+" in instruction and applied:
        a, b = applied
        x = int(instruction[2])
        new_ranges.append((a + x, b + x))
    elif "-" in instruction and applied:
        a, b = applied
        x = int(instruction[0])
        new_ranges.append((x - b, x - a))
    return new_ranges


INF = float("inf")


def run_ranged(instructions):
    ranges = {(-INF, INF): 1}

    for i, instruction in enumerate(instructions):
        instruction = instruction[6:].split(" ")

        new_ranges = {}
        for current, count in ranges.items():
            after_applied = apply_ranged(current, instruction)
            for keyset in after_applied:
                new_ranges[keyset] = new_ranges.get(keyset, 0) + count

        ranges = new_ranges

    return new_ranges


def apply(acc, instruction):
    if ">" in instruction or "<" in instruction:
        limit = int(instruction[-1])
        if ">" in instruction:
            if not (acc > limit):
                return acc
        else:
            if not (acc < limit):
                return acc
    if "+" in instruction:
        acc += int(instruction[2])
    elif "-" in instruction:
        acc = int(instruction[0]) - acc

    return acc


def run(acc, instructions):
    for instruction in instructions:
        instruction = instruction[6:].split(" ")
        acc = apply(acc, instruction)
    return acc


print("Part1:", run(2026, instructions))
print(
    "Part2:",
    sum(count for (a, b), count in run_ranged(instructions).items() if a <= 2026 <= b),
)
