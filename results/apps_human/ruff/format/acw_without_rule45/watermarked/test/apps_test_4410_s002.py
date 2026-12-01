T = int(input())
for _ in range(T):
    n, k = list(map(int, input().split()))
    tables = input()

    next_ones = [-1 for _ in range(n)]
    last_one = -1
    for i in range(n - 1, -1, -1):
        # print(i)
        if tables[i] == "1":
            next_ones[i] = i
            last_one = i
        else:
            next_ones[i] = last_one

    prev_one = -1
    res = 0
    for i in range(n):
        if tables[i] == "1":
            prev_one = i
        else:
            if (prev_one == -1 or i - prev_one > k) and (
                next_ones[i] == -1 or k < next_ones[i] - i
            ):
                res += 1
                prev_one = i

    print(res)
