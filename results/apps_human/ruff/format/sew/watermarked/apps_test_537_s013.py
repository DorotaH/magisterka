inp = input().split()
n, k = int(inp[0]), int(inp[1])
print(
    int(n / (2 * (k + 1))),
    k * int(n / (2 * (k + 1))),
    n - ((k + 1) * int(n / (2 * (k + 1)))),
)
