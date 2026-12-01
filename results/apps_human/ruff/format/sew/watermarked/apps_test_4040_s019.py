def move(rightmost, d, seq, current):
    plankno = seq[rightmost]
    # print(*seq)
    # while seq[rightmost] == plankno:
    moving = rightmost

    rem = rightmost - current - d
    rightmost += 1
    # print(rem)
    for i in range(0, rem):
        temp = seq[moving]
        seq[moving] = seq[moving - 1]
        seq[moving - 1] = temp
        moving = moving - 1

    # print(*seq, rightmost, moving)

    while rightmost != len(seq) and seq[rightmost] == plankno:
        seq[rightmost] = 0
        rightmost += 1

        seq[moving + 1] = plankno
        moving += 1

    # print(*seq, moving, rightmost)
    return (moving, rightmost)

    # break


n, m, d = list(map(int, input().split()))
arr = []
for j in input().split():
    arr.append(int(j))

planks = list()
for i in range(m):
    planks += [i + 1] * arr[i]

rem = [0] * (n - len(planks))
seq = rem + planks
# print(seq)
# print(rem, planks)

rightmost = n - 1
while 0 != seq[rightmost] and rightmost != -1:
    rightmost = rightmost - 1

rightmost += 1
current = -1
# print(rightmost, current)

for i in range(m):
    if not rightmost - current <= d:
        current, rightmost = move(rightmost, d, seq, current)
    else:
        current = n - 1
        break


# print(n-current)
if not n - current > d:
    print("YES")
    print(*seq)
else:
    print("NO")
