def read_data():
    n, m = map(int, input().strip().split())
    a = list(map(int, list(input().strip().split())))
    return n, m, a


def find(start, end, v):
    mid = int((start + end) / 2)
    if start == end:
        return start
    if end - start == 1:
        return end if a[end] <= v else start
    if a[mid] == v:
        return mid
    return find(start, mid, v) if v < a[mid] else find(mid, end, v)


def solve():
    val = -1
    for i in range(0, len(a) - 2):
        pos = find(i + 2, len(a) - 1, m + a[i])
        if a[pos] <= m + a[i] and (a[pos] - a[i + 1]) / (a[pos] - a[i]) > val:
            val = (a[pos] - a[i + 1]) / (a[pos] - a[i])
    return val


n, m, a = read_data()
print(solve())
