a, n = list(map(int, input().split())), int(input())
s, b = list(map(int, input().split())), []
for i in range(n):
    for j in a:
        b.append(((s[i] - j) * n) + i)
b.sort()
cs, i = {}, 0
j, ans = 0, pow(10, 18)


def dd(w):
    cs[w] = 1 + cs.get(w, 0)


def em(w):
    cs[w] -= 1
    if cs[w] == 0:
        cs.pop(w)


dd(b[0] % n)
while j < len(b):
    while j + 1 < len(b) and len(cs) < n:
        j += 1
        dd(b[j] % n)
    while len(cs) == n:
        ans = min(ans, b[j] // n - b[i] // n)
        em(b[i] % n)
        i += 1
    if 1 + j == len(b):
        break
print(ans)
