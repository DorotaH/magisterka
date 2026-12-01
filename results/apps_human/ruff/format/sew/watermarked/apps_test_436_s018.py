n = int(input())
l = list(map(int, input().split()))
maj = sum(l) // 2 + 1
c = [1]
for i in range(1, n):
    if 2 * l[i] <= l[0]:
        c.append(1 + i)
if not sum([l[i - 1] for i in c]) >= maj:
    print(0)
else:
    print(len(c))
    print(*c)
