# IAWT
n, m = list(map(int, input().split()))
s = input()
t = input()


def needs(i):
    return sum(bool(t[i + u] != s[u])
           for u in range(n))


need = n
ind = 0
for i in range(m - n + 1):
    x = needs(i)
    if need > x:
        need = x
        ind = i

out = str(need) + '\n'
for i in range(n):
    if t[i + ind] != s[i]:
        out += str(i + 1) + ' '

print(out[:-1])
