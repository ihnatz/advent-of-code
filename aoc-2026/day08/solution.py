from math import isqrt

input = open("input.txt").read()

seed, start, length = input.strip().split("\n")
seed = seed.split(": ")[-1]
start = int(start.split(": ")[-1])
length = int(length.split(": ")[-1])


def unwrap(seed, start, length):
    current = seed

    copy_id = 0
    copy_count = 1
    while len(current) < length + start:
        current += current[copy_id : copy_id + copy_count][::-1]
        copy_id += 1
        copy_count += 1

    return current[start - 1 : start + length - 1]


def f(x, seed):
    L = len(seed)
    while x > L:
        d = x - L
        n = (isqrt(8 * d + 1) - 1) // 2
        if n * (n + 1) // 2 < d:
            n += 1
        k = d - n * (n - 1) // 2
        x = 2 * n - k
    return seed[x - 1]


def unwrap_long(seed, start, length):
    return "".join(f(i, seed) for i in range(start, start + length))


print(unwrap(seed, start, length))
print(unwrap_long(seed, start + 100000000000000, length))
