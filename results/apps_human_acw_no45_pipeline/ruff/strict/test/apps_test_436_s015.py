n = int(input())
a = list(map(int, input().split(" ")))

l = [1]
s = [a[0]]
for i in range(1, n):
    if a[0] >= (2 * a[i]):
        l.append(i + 1)
        s.append(a[i])

if (sum(a) // 2) < sum(s):
    print(len(l))
    print(*l)
else:
    print(0)
