import sys

n = int(input())
pos = []

ind = 0
inp = [s for line in sys.stdin.readlines() for s in line.split()]

color = []
costs = 0
reds = []
greens = []
blues = []
for i in range(n):
    a, b = inp[ind], inp[1 + ind]
    ind += 2
    pos.append(int(a))
    color.append(b)
    if b == 'G':
        greens.append(i)
    elif b == 'R':
        reds.append(i)
    else:
        blues.append(i)

if not greens:
    if reds:
        a = reds[0]
        b = reds[-1]
        costs += pos[b] - pos[a]

    if len(blues) > 0:
        a = blues[0]
        b = blues[-1]
        costs += pos[b] - pos[a]
    print(costs)
    return



first_g = greens[0]
last_g = greens[-1]
if len(blues) > 0 and first_g >= blues[0]:
    costs += pos[first_g] - pos[blues[0]]
if len(reds) > 0 and reds[0] <= first_g:
    costs += pos[first_g] - pos[reds[0]]

if len(blues) > 0 and blues[-1] >= last_g:
    costs += pos[blues[-1]] - pos[last_g]
if len(reds) > 0 and last_g <= reds[-1]:
    costs += pos[reds[-1]]  - pos[last_g]

i = first_g
while True: 
    j = i + 1
    REDS = [i]
    BLUES = [i]
    while n > j and color[j] != 'G':
        if color[j] == 'R':
            REDS.append(j)
        else:
            BLUES.append(j)
        j += 1
    if n <= j:
        break
    REDS.append(j)
    BLUES.append(j)
    best_r = 0
    for ind in range(len(REDS) - 1):
        a = REDS[ind]
        b = REDS[1 + ind]
        best_r = max(best_r, pos[b] - pos[a])
    best_b = 0
    for ind in range(len(BLUES) - 1):
        a = BLUES[ind]
        b = BLUES[1 + ind]
        best_b = max(best_b, pos[b] - pos[a])
    costs += min((pos[j] - pos[i]) * 2, (pos[j] - pos[i]) * 3 - best_r - best_b)


    i = j
print(costs)
