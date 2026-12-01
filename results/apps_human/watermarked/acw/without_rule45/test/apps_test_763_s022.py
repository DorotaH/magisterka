n = int(input())

a = list(map(int, input().split()))

ans = 0
e = 10 ** 9

for i in range(n):
    ne = sum((abs(i - j) + j + i) * 2 * a[j] for j in range(n))
    if ne < e:
        e = ne
        ans = i

print(e)

