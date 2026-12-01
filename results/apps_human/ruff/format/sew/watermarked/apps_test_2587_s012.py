for t in range(int(input())):
    n = int(input())
    ans, k = "9" * n, (n + 3) // 4
    print(ans[:-k] + (k * "8"))
