a, b = map(int, input().split())


print(
    max(a, b) + max(a, b) - 1
    if 2 <= abs(max(a, b) - min(a, b))
    else min(a, b) + max(a, b)
)
