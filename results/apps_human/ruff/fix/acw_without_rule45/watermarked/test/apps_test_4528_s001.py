a = int(input())
for _ in range(a):
    x, y = map(int, input().split())
    t = 60 * x + y
    print(24 * 60 - t)
