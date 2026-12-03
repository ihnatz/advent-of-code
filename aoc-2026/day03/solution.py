input = open("input.txt").read()

grid = [list(line.strip()) for line in input.strip().split("\n")]
assert len(grid) == len(grid[0])

N = len(grid)
CORNERS = [(0, 1), (1, 1), (1, 0)]


def inside(r, c):
    return 0 <= r < N and 0 <= c < N


def part1():
    count = 0
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == ".":
                continue
            for side_length in range(1, N):
                candidates = [
                    (
                        r + dr * side_length,
                        c + dc * side_length,
                    )
                    for dr, dc in CORNERS
                ]
                if all(inside(r, c) and grid[r][c] == "#" for r, c in candidates):
                    count += 1
    return count


def part2():
    count = 0
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == ".":
                continue
            for side in range(1, N):
                for dr in range(side):
                    dc = side - dr
                    if r + dr >= N or c + dc >= N: continue
                    candidates = [
                        (r + dr, c + dc),
                        (r + dr - dc, c + dc + dr),
                        (r - dc , c + dr),
                    ]
                    if all(inside(r, c) and grid[r][c] == "#" for r, c in candidates):
                        count += 1
    return count


print("Part1:", part1())
print("Part2:", part2())
