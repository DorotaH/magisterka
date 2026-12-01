n = int(input())
a = list(map(int, input().split()))
num = 0
for i in range(n):
    if not a[i] < 0:
        num += a[i]
    else:
        num += -1 * a[i]

print(num)
