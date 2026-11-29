import bisect

seq = [i * (i * 3 + 1) // 2 for i in range(30000)]


def solve():
    n = int(input())
    cnt = 0
    while 1 < n:
        p = bisect.bisect_left(seq, 1 + n) - 1
        n -= seq[p]
        cnt += 1
    return cnt


tests = int(input())
for _ in range(tests):
    print(solve())
