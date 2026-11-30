n = int(input())
ratings = list(map(int, input().split()))

min_colors = len(set([r for r in ratings if r < 3200]))
max_colors = len(set([f(r) for r in ratings]))


def f(r):
    if r < 400:
        return "gray"
    if r < 800:
        return "brown"
    if r < 1200:
        return "green"
    if r < 1600:
        return "cyan"
    if r < 2000:
        return "blue"
    if r < 2400:
        return "yellow"
    if r < 2800:
        return "orange"
    if r < 3200:
        return "red"
    return "gray"


print(min_colors, max_colors)
