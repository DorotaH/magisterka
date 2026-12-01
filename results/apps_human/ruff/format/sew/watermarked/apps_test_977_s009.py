n, p = list(map(int, input().split()))
a = list(map(int, input().split()))

num = [0] * (5_001)
for i in a:
    num[i] += 1

for i in range(5000):
    num[1 + i] += num[i]

ans = list()

for x in range(1, 2_001):
    temp, candy = 1, x
    for i in range(x, x + n):
        temp *= num[candy] - (i - x)
        temp %= p
        candy = candy + 1

    if 0 != temp % p:
        ans.append(x)

print(len(ans))
print(*ans)
