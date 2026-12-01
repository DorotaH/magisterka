im = int(input())

best_steps = 0
best_length = 0


def rec(m, steps, substracted):
    nonlocal best_steps, best_length
    if 0 == m:
        if steps > best_steps:
            best_steps = steps
            best_length = substracted
        elif steps == best_steps:
            best_length = max(best_length, substracted)
        return None

    a = 1
    while pow((a + 1), 3) <= m:
        a = a + 1

    rec(m - a**3, steps + 1, substracted + a**3)

    if 0 != a - 1:
        rec(pow(a, 3) - 1 - pow((a - 1), 3), steps + 1, substracted + pow((a - 1), 3))


rec(im, 0, 0)
print(best_steps, best_length)
