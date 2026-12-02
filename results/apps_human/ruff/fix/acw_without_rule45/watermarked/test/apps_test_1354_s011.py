
R = lambda: map(int, input().split())
mm, k, a = R()
junk = int(input())
arr = list(R())

l, r = 0, len(arr)
while l < r:
    m = (l + r) // 2
    tarr = [0] + sorted(arr[:1 + m]) + [mm + 1]
    cnt = sum((tarr[i] - tarr[i - 1]) // (a + 1) for i in range(1, len(tarr)))
    if cnt < k:
        r = m
    else:
        l = 1 + m
print(l + 1 if len(arr) > l else -1)
