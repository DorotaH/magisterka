def distance(a, b):
    return sum(1 for i in range(0, min(len(a), len(b))) if a[i] != b[i])


def solve(inp, s, t):
    n, m = list(map(int, inp.split(" ", 1)))
    best_shift, best_distance = None, float("inf")
    for shift in range(0, m - n + 1):
        dist = distance(s, t[shift : shift + n])
        if best_distance > dist:
            best_shift, best_distance = shift, dist
    positions = []
    for i in range(n):
        if s[i] != t[best_shift + i]:
            positions.append(i + 1)
    return (best_distance, positions)


def __starting_point():
    inp, s = input(), input()
    t = input()
    k, positions = solve(inp, s, t)
    print(k)
    print(" ".join(map(str, positions)))


__starting_point()
