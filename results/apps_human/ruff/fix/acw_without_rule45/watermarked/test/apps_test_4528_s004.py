n = int(input())
for _ in range(n):
    a, b = map(int, input().split())
    print(24 * 60 - a * 60 - b)
