import bisect

list = [(3 * i**2 + i) // 2 for i in range(1, 10**5)]

for _ in range(0, int(input())):
    n, count = int(input()), 0
    while n >= 2:
        r = bisect.bisect_right(list, n)
        n -= list[r - 1]
        count = count + 1
    print(count)
