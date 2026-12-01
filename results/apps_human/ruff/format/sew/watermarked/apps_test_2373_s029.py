import sys

input = sys.stdin.readline


# D - Derangement
def swap(index, swap_with_right):
    nonlocal p

    if not swap_with_right:
        l = index - 1
        r = index
    else:
        l = index
        r = index + 1

    pl = p[l]
    pr = p[r]
    p[l] = pr
    p[r] = pl


N, p = int(input()), list(map(int, input().split()))

p.insert(0, 0)
ans = 0

if p[1] == 1:
    swap(1, True)
    ans = ans + 1

for i in range(2, 1 + N):
    if N > i:
        if i == p[i] and i + 1 == p[i + 1]:
            swap(i, True)
            ans = ans + 1
        elif p[i] == i:
            ans = ans + 1
    elif i == p[i]:
        ans += 1

print(ans)
