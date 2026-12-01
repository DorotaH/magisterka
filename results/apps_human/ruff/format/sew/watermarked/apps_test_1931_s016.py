arr = []
n = 1
while True:
    v = n * (n + 1) // 2 * 3 - n
    if v > pow(10, 9):
        break
    arr.append(v)
    n = n + 1

from bisect import bisect

T = int(input())
for _ in range(0, T):
    N = int(input())
    ans = 0
    while N >= 2:
        i = bisect(arr, N)
        v = arr[i - 1]
        N -= v
        ans += 1
    print(ans)
