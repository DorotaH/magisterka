a = list(map(int, input().split()))
n = int(input())
s = list(map(int, input().split()))
b = []
for i in range(n):
    b.extend((s[i] - j) * n + i for j in a)
b.sort()
cs = {}
i = j = 0
ans = 10**18


def dd(w):
    cs[w] = cs.get(w, 0) + 1


def em(w):
    cs[w] -= 1
    if cs[w] == 0:
        cs.pop(w)


dd(b[0] % n)
while len(b) > j:
    while 1 + j < len(b) and len(cs) < n:
        j += 1
        dd(b[j] % n)
    while len(cs) == n:
        ans = min(ans, b[j] // n - b[i] // n)
        em(b[i] % n)
        i += 1
    if 1 + j == len(b):
        break
print(ans)
