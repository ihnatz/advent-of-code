from itertools import product
from collections import deque
import heapq

DS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
]
INF = float("inf")

input = open("input.txt").read()
grids = [
    [list(line) for line in raw_grid.split("\n")]
    for raw_grid in input.strip().split("\n\n")
]


def solve_grid_single(grid):
    n, m = len(grid), len(grid[0])
    starts = [(r, c) for r, c in product(range(n), range(m)) if grid[r][c] == "@"]
    return sum([solve_room(grid, start) for start in starts])


def room_map(grid, start):
    q = deque([start])
    distances = {start: 0}
    while q:
        current = q.popleft()
        r, c = current

        for dr, dc in DS:
            nr, nc = r + dr, c + dc
            if grid[nr][nc] != "#" and (nr, nc) not in distances:
                q.append((nr, nc))
                distances[(nr, nc)] = distances[current] + 1

    return distances


def build_map(grid):
    n, m = len(grid), len(grid[0])
    shelters = [(r, c) for r, c in product(range(n), range(m)) if grid[r][c] == "S"]
    shelters_map = {}
    for s in shelters:
        shelters_map |= room_map(grid, s)
    return shelters_map


def h(state, shelters_map):
    return max(shelters_map[s] for s in state)


def solve_grid(grid):
    n, m = len(grid), len(grid[0])
    shelters_map = build_map(grid)

    start = frozenset(
        (r, c) for r, c in product(range(n), range(m)) if grid[r][c] == "@"
    )
    g_scores = {start: 0}
    f_scores = {start: h(start, shelters_map)}

    q = []
    heapq.heappush(q, (f_scores[start], start))

    while q:
        f_score, current = heapq.heappop(q)

        if f_score == g_scores[current]: # h(neighbor, shelters_map) == 0
            return g_scores[current]

        for dr, dc in DS:
            neighbor = walk(current, dr, dc, grid)
            tentative_g_score = g_scores[current] + 1
            if tentative_g_score < g_scores.get(neighbor, INF):
                g_scores[neighbor] = tentative_g_score
                f_scores[neighbor] = tentative_g_score + h(neighbor, shelters_map)
                heapq.heappush(q, (f_scores[neighbor], neighbor))

    raise


def walk(state, dr, dc, grid):
    new_state = []
    for r, c in state:
        nr, nc = r + dr, c + dc
        if grid[nr][nc] != "#":
            new_state.append((nr, nc))
        else:
            new_state.append((r, c))
    return frozenset(new_state)


def solve_room(grid, start):
    q = deque([(start, 0)])
    visited = set()
    while q:
        current, steps = q.popleft()
        r, c = current
        if grid[r][c] == "S":
            return steps
        if current in visited:
            continue
        visited.add(current)

        for dr, dc in DS:
            nr, nc = r + dr, c + dc
            if grid[nr][nc] != "#":
                q.append(((nr, nc), steps + 1))
    raise


t = 1
for grid in grids:
    t *= solve_grid_single(grid)
print("Part1:", t)

t = 1
for grid in grids:
    t *= solve_grid(grid)
print("Part2:", t)
