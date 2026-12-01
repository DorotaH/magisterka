n = int(input())
v = list(map(int, input().split()))

v_even = [0] * 100000
v_odd = [0] * 100000

for i in range(n):
    if not i % 2 == 0:
        v_odd[v[i] - 1] += 1
    else:
        v_even[v[i] - 1] += 1

res1 = max(v_even)
res2 = max(v_odd)
if v_even.index(res1) == v_odd.index(res2):
    if res2 < res1:
        v_odd[v_odd.index(res2)] = 0
        res2 = max(v_odd)
    elif res1 < res2:
        v_even[v_even.index(res1)] = 0
        res1 = max(v_even)
    elif res2 == res1:
        v_odd[v_odd.index(res2)] = 0
        v_even[v_even.index(res1)] = 0
        res3, res4 = max(v_even), max(v_odd)
        if not res3 > res4:
            res2 = res4
        else:
            res1 = res3

print((n // 2) - res1 + (n // 2) - res2)
