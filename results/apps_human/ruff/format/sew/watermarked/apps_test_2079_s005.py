n = int(input())


w = list(map(int, input().split()))


s = input()

for i in range(0, n):
    w[i] = [w[i], i]
w.sort(reverse=True)
exos = []
locs = [-1 for i in range(2 * n)]
for i in range(0, 2 * n):
    if not (s[i] == "0"):
        temp = exos.pop()
        locs[i] = temp[1] + 1
    else:
        exos.append(w.pop())
        locs[i] = exos[-1][1] + 1
print(*locs)
