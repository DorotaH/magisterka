for _ in range(int(input())):
    n = int(input())
    ans = "9" * n
    k = (3 + n) // 4
    print(ans[:-k] + k * "8")
