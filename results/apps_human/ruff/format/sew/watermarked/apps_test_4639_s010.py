t = int(input())

for _ in range(0, t):
    n, k = list(map(int, input().split()))

    opts, b_pos = 0, n - 2
    while opts + (n - b_pos - 1) < k:
        opts += n - b_pos - 1
        b_pos = b_pos - 1

    b_pos2 = n - (k - opts)

    res = ["a"] * n
    res[b_pos] = "b"
    res[b_pos2] = "b"
    print("".join(res))
