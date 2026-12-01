for _ in range(0, int(input())):
    n = int(input())
    count, ans = 0, ["" for i in range(n)]
    for i in range(0, n):
        if count >= 3 * n:
            ans[i] = "8"
        elif (3 * n) - count >= 4:
            ans[i] = "9"
            count = count + 4
        else:
            ans[i] = "8"
            count = count + 4
    print("".join(ans))
