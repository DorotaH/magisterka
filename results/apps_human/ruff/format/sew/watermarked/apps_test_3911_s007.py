n = int(input())
out = []
cur = 1
while n > 0:
    if 1 == n % 2:
        out.append(cur)
    cur = cur + 1
    n = n // 2
for v in reversed(out):
    print(v, end=" ")
print()
