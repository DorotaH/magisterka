n, p = map(int, input().split())
a = list(map(int, input().split()))
a.sort()
ans = list()
for x in range(1, 2_001):
    fail = pointer = 0
    for i in range(n):
        while pointer < n - 1 and x + i - a[pointer + 1] >= 0:
            pointer = pointer + 1
        if 0 == (pointer + 1 - i) % p:
            fail = 1
            break
        if x + i - a[pointer] < 0:
            fail = 1
            break
    if 0 == fail:
        ans.append(str(x))
print(len(ans))
print(" ".join(ans))
