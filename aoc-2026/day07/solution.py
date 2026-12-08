input = open("input.txt").read()
instructions = input.strip().split("\n")


def build():
    ex, ey = [], []
    for line in instructions:
        t = line.split()
        point = t[0]
        if t[1:3] == ["is", "at"]:
            ax, ay = map(int, t[3].split(","))
            ex.append({point: 1, "": -ax})
            ey.append({point: 1, "": -ay})
        elif t[3] == "from":
            dx, dy = map(int, t[2].split(","))
            s = t[4]
            ex.append({point: 1, s: -1, "": -dx})
            ey.append({point: 1, s: -1, "": -dy})
        else:
            a, b = t[3], t[5]
            ex.append({point: 2, a: -1, b: -1})
            ey.append({point: 2, a: -1, b: -1})
    return ex, ey


def substitute(eq, v, expr):
    c = eq.pop(v, 0)
    if not c:
        return
    for k, val in expr.items():
        eq[k] = eq.get(k, 0) + c * val
        if eq[k] == 0:
            del eq[k]


def eliminate(eqs):
    pivots = {}
    for eq in eqs:
        eq = dict(eq)
        for v in pivots.keys() & eq.keys():
            substitute(eq, v, pivots[v])
        eq = {k: c for k, c in eq.items() if c != 0}
        vars = [k for k in eq if k != ""]
        if not vars:
            continue
        v = vars[0]
        c = eq.pop(v)
        expr = {k: -val / c for k, val in eq.items()}
        for p in pivots.values():
            substitute(p, v, expr)
        pivots[v] = expr
    return pivots


ex, ey = build()
px, py = eliminate(ex), eliminate(ey)

print("Part1", ",".join([str(int(ps["SHOVEL"][""])) for ps in (px, py)]))
print("Part2", ",".join([str(int(ps["X"][""])) for ps in (px, py)]))
