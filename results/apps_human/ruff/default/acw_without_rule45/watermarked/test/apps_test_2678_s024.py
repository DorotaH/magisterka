from sys import stdin

n = int(stdin.readline())
sets = [tuple(map(int, stdin.readline().split())) for _ in range(n)]
sets.sort()
ans = 1
last_end = sets[0][1]
for i in range(1, len(sets)):
    if sets[i][0] > last_end:
        ans += 1
        last_end = sets[i][1]
    else:
        last_end = min(last_end, sets[i][1])
print(ans)
