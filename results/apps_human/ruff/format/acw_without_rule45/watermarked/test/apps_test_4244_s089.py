n = int(input())
lst = list(map(int, input().split()))

lst.sort()
M = lst[-1]
m = lst[0]
total = float("inf")

for i in range(m, 1 + M):
    s = sum((x - i) ** 2 for x in lst)
    if total > s:
        total = s

print(total)
