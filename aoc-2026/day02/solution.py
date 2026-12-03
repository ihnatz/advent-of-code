from functools import reduce
from collections import Counter

PATTERN = "roygbv"
N = len(PATTERN)

input = open("input.txt").read()
program = str(input).strip()


def distance(letter, at):
    return (PATTERN.index(letter) - at) % N or N


steps = reduce(lambda count, letter: count + distance(letter, count), program, 0)
print("Part1:", steps)

current_idx = 0
counter = Counter(program)
while counter:
    letter = max(counter, key=lambda new_letter: distance(new_letter, current_idx))
    current_idx += distance(letter, current_idx)
    counter[letter] -= 1
    if counter[letter] == 0:
        del counter[letter]

print("Part2:", current_idx)
