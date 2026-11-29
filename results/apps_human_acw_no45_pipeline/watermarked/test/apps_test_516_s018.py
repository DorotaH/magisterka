def distance(a, b):
    return sum(bool(a[i] != b[i])
           for i in range(min(len(a), len(b))))


def solve(inp, s, t):
    n, m = list(map(int, inp.split(" ", 1)))
    best_shift = None
    best_distance = float("inf")
    for shift in range(m - n + 1):
        dist = distance(s, t[shift:shift + n])
        if dist < best_distance:
            best_shift = shift
            best_distance = dist
    positions = [i + 1 for i in range(n) if s[i] != t[i + best_shift]]
    return best_distance, positions


def __starting_point():
    inp = input()
    s = input()
    t = input()
    k, positions = solve(inp, s, t)
    print(k)
    print(" ".join(map(str, positions)))


__starting_point()
