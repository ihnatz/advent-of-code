from collections import Counter, defaultdict
from enum import Enum

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
SHAPE = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
SHAPE_BY_DIRS = {frozenset(v): k for k, v in SHAPE.items()}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


class Edge(Enum):
    MAYBE = 0
    YES = 1
    NO = 2


def edge(a, b):
    return frozenset((a, b))


class Board:
    def __init__(self, text):
        self.grid = [list(line.strip()) for line in text.strip().split("\n")]
        self.n = len(self.grid)
        self.cells = [
            (r, c)
            for c in range(self.n)
            for r in range(self.n)
            if self.grid[r][c] == "."
        ]
        self.edges = {}
        self._parse_edges()
        self._components = [
            (r, c)
            for c in range(self.n)
            for r in range(self.n)
            if self.grid[r][c] != "#"
        ]

    def _next_candidate(self, edges):
        return next(
            (edge_ for edge_, state in edges.items() if state is Edge.MAYBE), None
        )

    def solve_loop(self, now_edges):
        edges = dict(now_edges)
        if not self.propagate(edges) or self._has_loop(edges):
            return None
        candidate = self._next_candidate(edges)
        if not candidate:
            return edges
        for guess in (Edge.YES, Edge.NO):
            trial = dict(edges)
            trial[candidate] = guess
            if result := self.solve_loop(trial):
                return result
        return None

    def _has_loop(self, edges):
        visited = set()
        for start in self._components:
            if start in visited:
                continue
            prev, current, count = None, start, 0
            while True:
                visited.add(current)
                count += 1
                to_go = next(
                    (
                        n
                        for _, n in self._neighbors(*current)
                        if n != prev and edges[edge(current, n)] == Edge.YES
                    ),
                    None,
                )
                if not to_go:
                    break
                if to_go == start:
                    if count < len(self._components):
                        return True
                    break
                if to_go in visited:
                    break
                prev, current = current, to_go

        return False

    def propagate(self, edges):
        changed = True
        while changed:
            changed = False
            for r, c in self.cells:
                connections = Counter(
                    edges[edge((r, c), n)] for _, n in self._neighbors(r, c)
                )
                yes, maybe = connections[Edge.YES], connections[Edge.MAYBE]

                if yes > 2 or yes + maybe < 2:
                    return False

                if maybe and (yes == 2 or maybe + yes == 2):
                    connection = Edge.YES if yes != 2 else Edge.NO
                    for _, _neighbor in self._neighbors(r, c):
                        if edges[edge((r, c), _neighbor)] == Edge.MAYBE:
                            edges[edge((r, c), _neighbor)] = connection
                            changed = True
        return True

    def cost(self):
        return sum(
            COST.get(self._at(r, c), 0) * (1 + r + 1000 * c)
            for c in range(self.n)
            for r in range(self.n)
        )

    def _parse_edges(self):
        for r, c in self.cells:
            for _, n in self._neighbors(r, c):
                self.edges[edge((r, c), n)] = Edge.MAYBE

        for r, line in enumerate(self.grid):
            for c, cell in enumerate(line):
                if cell not in SHAPE:
                    continue
                for d, n in self._neighbors(r, c):
                    self.edges[edge((r, c), n)] = (
                        Edge.YES if d in SHAPE[cell] else Edge.NO
                    )

    def _at(self, r, c):
        if self.grid[r][c] == "#":
            return "#"
        connected = frozenset(
            d
            for d, neighbor in self._neighbors(r, c)
            if self.edges.get(edge((r, c), neighbor)) == Edge.YES
        )
        return SHAPE_BY_DIRS.get(connected, ".")

    def _neighbors(self, r, c):
        for d, (dr, dc) in DIRS.items():
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.n and 0 <= nc < self.n and self.grid[nr][nc] != "#":
                yield d, (nr, nc)

    def render(self):
        return "\n".join(
            "".join(self._at(r, c) for c in range(self.n)) for r in range(self.n)
        )


board = Board(open("input.txt").read())
board.propagate(board.edges)
print("Part1:", board.cost())
board.edges = board.solve_loop(board.edges)
print("Part2:", board.cost())

# time uv run --python pypy3 solution.py
# Part1: 8028864417
# Part2: 8755174052
# uv run --python pypy3 solution.py  146.98s user 1.98s system 99% cpu 2:28.96 total
