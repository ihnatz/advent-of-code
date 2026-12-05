input = open("input.txt").read()
buttons = [value[1:-1] for value in input.strip().split(" ")]

ops = {}
for button in buttons:
    if len(button) == 1:
        digit = button
        ops[button] = lambda x, digit=digit: (
            int(digit) if x == 0 else int(str(x) + digit)
        )
    elif button[0] == "*":
        digit = button[-1]
        ops[button] = lambda x, digit=digit: x * int(digit)
    elif button[0] == "/":
        digit = button[-1]
        ops[button] = lambda x, digit=digit: x // int(digit)
    elif button[1] + button[2] == "->":
        a = button[0]
        b = button[3]
        ops[button] = lambda x, a=a, b=b: int(
            "".join([t if t != a else b for t in str(x)])
        )
    elif button == "oct":
        ops[button] = lambda x: int(format(x, "o"))
    elif button == "bksp":
        ops[button] = lambda x: 0 if x == 0 or x < 10 else int(str(x)[:-1])
    else:
        raise

possilbe = set()
for k1, op1 in ops.items():
    for k2, op2 in ops.items():
        for k3, op3 in ops.items():
            possilbe.add(op3(op2(op1(0))))

print("Part1", sum(possilbe))


visited = set()
q = [0]
while q:
    current = q.pop()
    if current > 9999 or current in visited:
        continue
    visited.add(current)
    for op in ops.values():
        q.append(op(current))

print("Part2", sum(visited))
