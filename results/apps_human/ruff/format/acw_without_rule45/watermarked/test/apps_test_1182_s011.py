r, c, n, k = list(map(int, input().split()))
alt = []
count = 0
for _ in range(n):
    a, b = list(map(int, input().split()))
    alt.append([a - 1, b - 1])
for x1 in range(r):
    for x2 in range(x1 + 1):
        for y1 in range(c):
            for y2 in range(1 + y1):
                d = sum(
                    bool(
                        (
                            x1 >= alt[i][0]
                            and x2 <= alt[i][0]
                            and alt[i][1] <= y1
                            and y2 <= alt[i][1]
                        )
                    )
                    for i in range(n)
                )
                if k <= d:
                    count += 1
print(count)
