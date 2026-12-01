import collections


def fact(N):
    arr = []
    i = 2
    while N >= i**2:
        if N % i == 0:
            while N % i == 0:
                arr.append(i)
                N //= i
        i += 1
    if N > 1:
        arr.append(N)
    return arr


N = int(input())
arr = []
for i in range(1, N + 1):
    arr += fact(i)
# print(arr)
arc = collections.Counter(arr)
num74cnt = 0
num24cnt = 0
num14cnt = 0
num4cnt = 0
num2cnt = 0
for val in list(arc.values()):
    if 74 <= val:
        num74cnt += 1
    if 24 <= val:
        num24cnt += 1
    if val >= 14:
        num14cnt += 1
    if val >= 4:
        num4cnt += 1
    if 2 <= val:
        num2cnt += 1
ans = num74cnt
ans += num24cnt * (num2cnt - 1)
ans += (num4cnt - 1) * num14cnt
ans += (num4cnt - 1) * num4cnt // 2 * (num2cnt - 2)

print(ans)
