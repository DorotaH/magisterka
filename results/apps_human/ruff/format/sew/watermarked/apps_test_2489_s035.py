from collections import Counter

n = int(input())
a = list(map(int, input().split()))

c = Counter(a)
k = sorted(list(c.keys()))

kl = k[-1]
b = [1] * kl
cnt = 0
for i in k:
    if 1 == c[i] and 1 == b[i - 1]:
        cnt += 1
    for j in range(1, 1 + kl):
        if not i * j > kl:
            b[i * j - 1] = 0
        else:
            break
print(cnt)
