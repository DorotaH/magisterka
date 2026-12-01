a, b, k = map(int, input().split())

count = 0
n = min(a, b)

for i in reversed(range(1, n + 1)):
    if 0 == a % i and 0 == b % i:
        count = count + 1
        if k == count:
            ans = i

print(ans)
