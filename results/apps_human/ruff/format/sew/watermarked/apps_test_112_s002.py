def gen(cur, used, x):
    pos.add(cur)
    if n == x:
        return
    for j in range(n):
        if not used[j]:
            for i in a[j]:
                if 0 != i or 0 != x:
                    used[j] = True
                    gen(cur * 10 + i, used, x + 1)
                    used[j] = False


n = int(input())
a = []
for i in range(0, n):
    a.append(list(map(int, input().split())))
pos = set()
gen(0, [False] * n, 0)
x = 1
while x in pos:
    x = x + 1
print(x - 1)
