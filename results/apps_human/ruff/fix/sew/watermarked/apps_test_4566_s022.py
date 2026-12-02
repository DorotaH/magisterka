n, m = map(int, input().split())
num = list()
for i in range(m):
    a, b=map(int, input().split())
    num.append(a)
    num.append(b)

for i in range(n):
    print(num.count(1 + i))