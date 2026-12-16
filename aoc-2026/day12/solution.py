from collections import deque, defaultdict
from heapq import heappop, heappush
from itertools import count

input = open("input.txt").read()

DS = ((-1, 0), (1, 0), (0, -1), (0, 1))
DIRECTIONS = {
    "N": (-1, 0),
    "S": (1, 0),
    "W": (0, -1),
    "E": (0, 1),
}

SIDES = ("N", "S", "W", "E")

OPPOSITE = {
    "N": "S",
    "S": "N",
    "W": "E",
    "E": "W",
}


def fill(g, start):
    R, C = len(g), len(g[0])
    distances = {start: 0}
    q = deque([start])
    while q:
        current = q.popleft()
        r, c = current
        for dr, dc in DS:
            nr, nc = r + dr, c + dc
            if nr < 0 or nr >= R or nc < 0 or nc >= C:
                continue
            if g[nr][nc] == "#":
                continue
            if (nr, nc) not in distances:
                distances[(nr, nc)] = distances[current] + 1
                q.append((nr, nc))
    return distances


def find_doors(g):
    R, C = len(g), len(g[0])
    doors = {
        "N": (0, C // 2),
        "S": (R - 1, C // 2),
        "E": (R // 2, C - 1),
        "W": (R // 2, 0),
    }
    connections = defaultdict(dict)
    for from_direction, (r, c) in doors.items():
        if g[r][c] != ".":
            continue

        distances = fill(g, (r, c))
        for to_direction, point in doors.items():
            if point == (r, c):
                continue
            if point in distances:
                connections[from_direction][to_direction] = distances[point]

    return dict(connections)


def dijkstra(graph, starts):
    distances = {}
    queue = []
    serial = count()

    for node in starts:
        distances[node] = 0
        heappush(queue, (0, next(serial), node))

    while queue:
        distance, _, node = heappop(queue)

        if distance != distances[node]:
            continue

        for neighbour, weight in graph[node]:
            new_distance = distance + weight

            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                heappush(queue, (new_distance, next(serial), neighbour))

    return distances


def mundane_metric(doors):
    return {
        entry: {exit: distances[exit] for exit in SIDES if exit in distances}
        for entry in SIDES
        if (distances := doors.get(entry))
    }


def compose(template, previous):
    R, C = len(template), len(template[0])
    graph = defaultdict(list)

    def add_edge(a, b, weight):
        graph[a].append((b, weight))

    for r in range(R):
        for c in range(C):
            metric = previous[template[r][c]]

            for entry, exits in metric.items():
                for exit, distance in exits.items():
                    add_edge((r, c, entry), (r, c, exit), distance)

    for r in range(R):
        for c in range(C):
            if c < C - 1:
                add_edge((r, c, "E"), (r, c + 1, "W"), 1)
                add_edge((r, c + 1, "W"), (r, c, "E"), 1)

            if r < R - 1:
                add_edge((r, c, "S"), (r + 1, c, "N"), 1)
                add_edge((r + 1, c, "N"), (r, c, "S"), 1)

    boundary = {
        "N": [(0, c, "N") for c in range(C)],
        "S": [(R - 1, c, "S") for c in range(C)],
        "W": [(r, 0, "W") for r in range(R)],
        "E": [(r, C - 1, "E") for r in range(R)],
    }

    result = {}

    for entry in SIDES:
        distances = dijkstra(graph, boundary[entry])
        result[entry] = {}

        for exit in SIDES:
            candidates = [
                distances[node] for node in boundary[exit] if node in distances
            ]

            if candidates:
                result[entry][exit] = min(candidates)

    return result


rooms = {}
doors = {}
for desc in input.strip().split("\n\n\n"):
    name, rec, mun = desc.split("\n\n")
    name = name.split('"')[1]
    rec = [list(line) for line in rec.split("\n")]
    mun = [list(line) for line in mun.split("\n")]

    doors[name] = find_doors(mun)
    rooms[name] = (rec, mun)

level = {name: mundane_metric(doors[name]) for name in rooms}

for _ in range(8):
    level = {name: compose(recursive, level) for name, (recursive, _) in rooms.items()}

answer = compose(rooms["T"][0], level)
print("Part1", answer["W"]["E"])
