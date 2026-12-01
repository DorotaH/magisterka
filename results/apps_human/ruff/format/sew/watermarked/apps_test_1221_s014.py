n, m = list(map(int, input().split()))
a, b = list(map(int, input().split())), list(map(int, input().split()))

print(
    min(
        [
            max([b[k] * a[j] for j in range(0, n) for k in range(0, m) if j != i])
            for i in range(0, n)
        ]
    )
)
