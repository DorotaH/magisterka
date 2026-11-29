n = int(input())
if n & 1 and 5 <= n:
    print(1, (n - 5) // 2 + 1)
else:
    print("NO")
