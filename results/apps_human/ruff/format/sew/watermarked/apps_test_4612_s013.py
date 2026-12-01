a, b = map(int, input().split())
if not ((a % 2 == 0 and b % 2 == 0) or (a % 2 == 1 and b % 2 == 1)):
    print(((a + b) // 2) + 1)
else:
    print((a + b) // 2)
