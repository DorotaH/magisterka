n = int(input())
if not (n & 1 and n >= 5):
    print("NO")
else:
    print(1, (n - 5) // 2 + 1)
