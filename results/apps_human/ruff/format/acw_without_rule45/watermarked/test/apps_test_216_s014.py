R = lambda: map(int, input().split())

n = int(input())

a = list(R())

s = 0

for i in range(n):
    if 0 <= a[i]:
        s += a[i]
    else:
        s -= a[i]

print(s)
