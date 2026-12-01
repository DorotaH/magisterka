n, m = map(int, input().split())
a = [int(i) for i in input().split()]
b = [int(i) for i in input().split()]
b.append(-1)

f = ans = 0

for i in a:
    if b[f] >= i:
        f = f + 1
        ans = ans + 1

print(ans)
