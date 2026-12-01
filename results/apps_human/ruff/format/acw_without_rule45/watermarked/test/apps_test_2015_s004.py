from math import ceil

for _ in range(int(input())):
    r, g, b = list(map(int, input().split()))
    n = g + r + b

    ok = True
    for e in [r, g, b]:
        if ceil(n / 2) < e:
            ok = False

    print("No" if not ok else "Yes")
