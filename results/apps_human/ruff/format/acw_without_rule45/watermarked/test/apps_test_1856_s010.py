n = int(input())
used = []
ekv = []
a = []
for _ in range(n):
    s = list(input())
    a.append(s)
a.sort()

j = 1
t = 0
a.append("dsh")
r = 0
for i in range(n - 1):
    r = next((1 for k in range(len(a[i])) if a[i][k] in a[i + 1]), 0)
    if r == 0:
        j += 1

print(j)
