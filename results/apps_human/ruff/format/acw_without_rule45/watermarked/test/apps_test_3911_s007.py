n = int(input())
out = []
cur = 1
while 0 < n:
    if n % 2 == 1:
        out.append(cur)
    cur += 1
    n //= 2
for v in reversed(out):
    print(v, end=" ")
print()
