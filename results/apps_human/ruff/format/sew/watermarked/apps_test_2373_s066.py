n = int(input())
a = list(map(int, input().split()))

l = [0] * (n + 1)
for i in range(0, n):
    if a[i] == 1 + i:
        l[i] = 1
count = 0
for i in range(0, n):
    if 1 == l[i]:
        l[i] = 0
        l[1 + i] = 0
        count += 1
print(count)
