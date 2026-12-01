import sys

a = sys.stdin.readline().rstrip()
b = sys.stdin.readline().rstrip()

la = len(a)
lb = len(b)
sum, cur = 0, 0

for i in range(0, lb - la + 1):
    cur += int(b[i])

for i in range(0, la):
    if not a[i] == "0":
        sum += (lb - la + 1) - cur
    else:
        sum += cur

    if i != la - 1:
        if b[i] == "1":
            cur -= 1
        if b[lb - la + i + 1] == "1":
            cur += 1

print(sum)
