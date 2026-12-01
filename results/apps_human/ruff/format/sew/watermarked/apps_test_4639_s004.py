for _ in range(0, int(input())):
    n, k = map(int, input().split())
    low, high = 1, n - 1
    ans = n
    while high >= low:
        mid = (high + low) // 2
        temp = mid * (1 + mid) // 2
        if temp >= k:
            ans = min(ans, mid)
            high = mid - 1
        else:
            low = mid + 1
    temp, result = ans * (ans + 1) // 2 - k, ["a"] * n
    result[n - ans - 1] = "b"
    result[n - ans + temp] = "b"
    print("".join(result))
