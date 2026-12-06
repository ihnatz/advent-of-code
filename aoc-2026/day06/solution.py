from itertools import product
from collections import deque

if True:
    input = open("input.txt").read()
    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    at = "2026"
else:
    input = open("sample.txt").read()
    anchors = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    at = "7"

g = {}
for line in input.strip().split():
    id, conns = line.split("-")
    for conn in conns.split(","):
        g[id] = g.get(id) or []
        g[id].append(conn)
        g[conn] = g.get(conn) or []
        g[conn].append(id)


def bfs(source, g):
    distances = {}
    q = deque([(source, 0)])
    visited = {source}
    while q:
        current, dist = q.popleft()
        distances[current] = dist
        for neighbor in g[current]:
            if neighbor in visited:
                continue
            visited.add(neighbor)
            q.append((neighbor, dist + 1))
    return distances


def remap(g):
    corners = [name for name, conns in g.items() if len(set(conns)) == 2]

    ca = corners[0]
    dists_from_a = bfs(ca, g)

    side = min(
        {dists_from_a[corners[1]], dists_from_a[corners[2]], dists_from_a[corners[3]]}
    )

    cb = next(corner for corner in corners if dists_from_a[corner] == side)
    dists_from_b = bfs(cb, g)

    remapped = {}
    for node in g:
        nx = (dists_from_a[node] - dists_from_b[node] + side) // 2
        ny = (dists_from_a[node] + dists_from_b[node] - side) // 2
        remapped[node] = (nx, ny)
    return remapped


def transform(p, swap, flip_x, flip_y, dx=0, dy=0):
    x, y = p
    if swap:
        x, y = y, x
    if flip_x:
        x = -x
    if flip_y:
        y = -y
    return (x + dx, y + dy)


def locate(at, g):
    remapped = remap(g)
    for swap, flip_x, flip_y in product([False, True], repeat=3):
        x1, y1 = transform(remapped["1"], swap, flip_x, flip_y)
        shift_x = anchors["1"][0] - x1
        shift_y = anchors["1"][1] - y1

        if all(
            transform(remapped[name], swap, flip_x, flip_y, shift_x, shift_y) == anchor
            for name, anchor in anchors.items()
        ):
            return transform(remapped[at], swap, flip_x, flip_y, shift_x, shift_y)


print("Part1", min(g, key=lambda node: max(bfs(node, g).values())))
print("Part2", ",".join(map(str, locate(at, g))))
