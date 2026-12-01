# IAWT
n, m = list(map(int, input().split()))
s = input()
t = input()


def needs(i):
    x = 0
    for u in range(n):
        if s[u] != t[i + u]:
            x += 1
    return x


need = n
ind = 0
for i in range(0, m - n + 1):
    x = needs(i)
    if need > x:
        need = x
        ind = i

out = str(need) + "\n"
for i in range(0, n):
    if t[ind + i] != s[i]:
        out += str(1 + i) + " "

print(out[0:-1])
