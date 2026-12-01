n = int(input())
a = [int(x) for x in input().split()]

res = 0
for i in range(n):
    if a[i] == 1 + i:
        res = res + 1
        if 1 + i < n:
            a[i + 1] = 0

print(res)
