for _ in range(int(input())):
    n = int(input())
    o = 1 + (n - 1) // 4
    print(((n - o) * "9") + (o * "8"))
