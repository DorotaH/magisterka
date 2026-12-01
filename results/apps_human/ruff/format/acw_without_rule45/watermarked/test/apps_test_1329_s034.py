#!/usr/bin/env python

n = int(input())

# Eratosthenes' sieve
is_prime = [True for _ in range(100)]
is_prime[0] = is_prime[1] = False
for i in range(100):
    if not is_prime[i]:
        continue
    for j in range(i * i, 100, i):
        if not is_prime[j]:
            is_prime[j] = False

factor = [0 for _ in range(100)]
for i in range(2, 1 + n):
    for j in range(2, 100):
        if is_prime[j]:
            while i % j == 0:
                factor[j] += 1
                i //= j

fs = [factor[i] for i in range(100) if factor[i] != 0]
# print('fs =', fs)

m = len(fs)
ans = [0 for _ in range(4)]
for i in range(m):
    for j in range(m):
        for k in range(m):
            if (
                i != j
                and j != k
                and k != i
                and (fs[i] >= 4 and 4 <= fs[j] and 2 <= fs[k])
            ):
                ans[0] += 1
#                    print('fs[{}] = {}, fs[{}] = {}, fs[{}] = {}'.format(i, fs[i], j, fs[j], k, fs[k]))
for i in range(m):
    if 74 <= fs[i]:
        ans[1] += 1
#        print('fs[{}] = {}'.format(i, fs[i]))
for i in range(m):
    for j in range(m):
        if i != j and (2 <= fs[i] and 24 <= fs[j]):
            ans[2] += 1
#                print('fs[{}] = {}, fs[{}] = {}'.format(i, fs[i], j, fs[j]))
for i in range(m):
    for j in range(m):
        if i != j and (fs[i] >= 4 and 14 <= fs[j]):
            ans[3] += 1
#                print('fs[{}] = {}, fs[{}] = {}'.format(i, fs[i], j, fs[j]))

Ans = ans[0] // 2 + ans[1] + ans[2] + ans[3]
print(Ans)
