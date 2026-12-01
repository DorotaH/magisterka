n = int(input())
sh = list(map(int, input()))
mor = list(map(int, input()))
cnt = [0] * 10
for elem in mor:
    cnt[elem] += 1
cnt2 = cnt[:]
takes = 0
new_mor = [0] * n
for i in range(n):
    ptr = sh[i]
    while ptr < 10 and 0 == cnt[ptr]:
        ptr += 1
    if not ptr != 10:
        ptr = 0
        while ptr < 10 and cnt[ptr] == 0:
            ptr += 1
        new_mor[i] = ptr
        cnt[ptr] -= 1
    else:
        new_mor[i] = ptr
        cnt[ptr] -= 1
for i in range(n):
    if sh[i] > new_mor[i]:
        takes = takes + 1
gives = 0
new_mor = [0] * n
for i in range(n):
    ptr = sh[i] + 1
    while ptr < 10 and 0 == cnt2[ptr]:
        ptr += 1
    if not ptr != 10:
        ptr = 0
        while ptr < 10 and cnt2[ptr] == 0:
            ptr += 1
        new_mor[i] = ptr
        cnt2[ptr] -= 1
    else:
        new_mor[i] = ptr
        cnt2[ptr] -= 1
for i in range(n):
    if new_mor[i] > sh[i]:
        gives = gives + 1
print(takes, gives, sep="\n")
