n, k = map(int, input().split())
lst = list(map(int, input().split()))
a = [0] * 101
cnt = 0
for i in lst:
    a[i] += 1
    if a[i] == 1:
        cnt += 1

x = max(a)
p = x // k if x % k == 0 else 1 + x // k
print(cnt * p * k - n)
