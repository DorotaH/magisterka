n = int(input())
a = [*map(int, input().split())]
d = list()
for i in range(min(a), max(a) + 1):
    temp = [(a[j] - i) ** 2 for j in range(n)]
    d.append(sum(temp))
print(min(d))
