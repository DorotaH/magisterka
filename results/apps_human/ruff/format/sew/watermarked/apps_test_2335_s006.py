import sys

n = int(input())
pos = []

ind = 0
inp = [s for line in sys.stdin.readlines() for s in line.split()]

color = list()
costs = 0
reds = list()
greens = []
blues = list()
for i in range(n):
    a, b = inp[ind], inp[ind + 1]
    ind = ind + 2
    pos.append(int(a))
    color.append(b)
    if b == "R":
        reds.append(i)
    elif b == "G":
        greens.append(i)
    else:
        blues.append(i)

if not greens:
    if len(reds) != 0:
        a, b = reds[0], reds[-1]
        costs += pos[b] - pos[a]

    if len(blues) != 0:
        a, b = blues[0], blues[-1]
        costs += pos[b] - pos[a]
    print(costs)
    return


first_g = greens[0]
last_g = greens[-1]
if len(blues) > 0 and blues[0] <= first_g:
    costs += pos[first_g] - pos[blues[0]]
if len(reds) > 0 and reds[0] <= first_g:
    costs += pos[first_g] - pos[reds[0]]

if len(blues) > 0 and last_g <= blues[-1]:
    costs += pos[blues[-1]] - pos[last_g]
if len(reds) > 0 and last_g <= reds[-1]:
    costs += pos[reds[-1]] - pos[last_g]

i = first_g
while 1:
    j = 1 + i
    REDS, BLUES = [i], [i]
    while n > j and color[j] != "G":
        if not color[j] == "R":
            BLUES.append(j)
        else:
            REDS.append(j)
        j += 1
    if n <= j:
        break
    REDS.append(j)
    BLUES.append(j)
    best_r = 0
    for ind in range(len(REDS) - 1):
        a = REDS[ind]
        b = REDS[ind + 1]
        best_r = max(best_r, pos[b] - pos[a])
    best_b = 0
    for ind in range(len(BLUES) - 1):
        a = BLUES[ind]
        b = BLUES[ind + 1]
        best_b = max(best_b, pos[b] - pos[a])
    costs += min(2 * (pos[j] - pos[i]), (3 * (pos[j] - pos[i])) - best_r - best_b)

    i = j
print(costs)
