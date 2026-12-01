import collections


def solve(sets):
    n = len(sets)
    sets.sort(key=lambda x: x[0])

    s = sets[0][0]
    f = sets[0][1]
    ans = 1

    for i in range(1, n):
        if not sets[i][0] <= f:
            ans += 1
            s = sets[i][0]
            f = sets[i][1]
        else:
            s = max(s, sets[i][0])
            f = min(f, sets[i][1])

    return ans


n, sets = int(input().strip()), []
# [n,m] = list(map(int, input().strip().split()))

for i in range(n):
    sets.append(list(map(int, input().strip().split())))

print(solve(sets))
