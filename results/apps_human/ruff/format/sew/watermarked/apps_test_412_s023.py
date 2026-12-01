n = int(input())
a = list(map(int, input().split()))

k = 1

for i in range(0, n):
    k *= 2
    while 0 == a[i] % k:
        k *= 2
    k //= 2
x = 0
for i in range(0, n):
    if 0 == a[i] % k:
        # print(1,end=' ')
        x += 1
# print()
print(k, x)
