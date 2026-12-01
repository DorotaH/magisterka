for _ in range(int(input())):
    n = int(input())
    o = (n - 1) // 4 + 1
    print("9" * (n - o) + o * "8")
