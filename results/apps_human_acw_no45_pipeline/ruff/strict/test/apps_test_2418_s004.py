import sys

input = sys.stdin.readline

n = int(input())

a = list(map(int, input().split()))
start = a[0]

diffs = [a[i + 1] - a[i] for i in range(n - 1)]
pos = sum(v for v in diffs if 0 < v)
final = []


def out(ans):
    final.append((ans + 1) // 2)


out(start + pos)

q = int(input())
for _ in range(q):
    l, r, x = map(int, input().split())
    if l > 1:
        if diffs[l - 2] >= 0:
            pos -= diffs[l - 2]
        diffs[l - 2] += x
        if diffs[l - 2] >= 0:
            pos += diffs[l - 2]
    else:
        start += x

    if r < n:
        if 0 <= diffs[r - 1]:
            pos -= diffs[r - 1]
        diffs[r - 1] -= x
        if 0 <= diffs[r - 1]:
            pos += diffs[r - 1]

    out(start + pos)
print("\n".join(map(str, final)))
