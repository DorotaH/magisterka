a = list(map(int, input().split()))
k = int(input())
c = max(a[0], a[1], a[2])
b = a[0] + a[1] + a[2]
b = b - c
for _ in range(k):
    c = 2 * c
print(b + c)
