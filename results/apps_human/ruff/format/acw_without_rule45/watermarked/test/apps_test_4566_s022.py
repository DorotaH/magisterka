n, m = map(int, input().split())
num = []
for _ in range(m):
    a, b = map(int, input().split())
    num.extend((a, b))
for i in range(n):
    print(num.count(i + 1))
