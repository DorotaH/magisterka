from math import *

n, m, k = list(map(int, input().split()))
a, b = list(map(int, input().split()))
pod_a = ceil(a / (k * m))
pod_b = ceil(b / (k * m))
aa = a % (k * m)
if aa == 0:
    aa = k * m
bb = b % (k * m)
if bb == 0:
    bb = k * m
et_a = ceil(aa / k)
et_b = ceil(bb / k)
# print(pod_a, pod_b)
# print(et_a, et_b)
cnt = 0
if pod_a != pod_b:
    cnt += min(5 * (et_a - 1), et_a + 10 - 1)
    # print(cnt)
    et_a = 1
    if pod_a > pod_b:
        pod_b, pod_a = pod_a, pod_b
    cnt += 15 * min(pod_b - pod_a, n - (pod_b - pod_a))
    # print(cnt)
cnt += min(5 * abs(et_a - et_b), abs(et_a - et_b) + 10)
print(cnt)
