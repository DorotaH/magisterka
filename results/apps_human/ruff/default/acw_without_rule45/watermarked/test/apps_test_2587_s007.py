for _ in range(int(input())):
    n = int(input())
    k = (3 + n) // 4
    print("9" * (n - k) + k * "8")
