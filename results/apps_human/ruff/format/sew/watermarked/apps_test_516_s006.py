n, m = list(map(int, input().split()))
s = input()
t = input()


tot = 1000000000
pos = []

for k in range(0, m - n + 1):
    ctot, cpos = 0, []

    for e in range(0, n):
        if t[e + k] != s[e]:
            cpos.append(1 + e)
            ctot += 1

    if ctot < tot:
        pos = cpos
        tot = ctot

print(tot)
print(*pos)
