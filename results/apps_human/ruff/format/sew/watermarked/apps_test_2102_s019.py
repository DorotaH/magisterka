la = input().split()
la = list(map(int, la))
t, lb = input(), input().split()
lb = list(map(int, lb))
lenb = len(lb)
l = [(lb[j] - i, j) for i in la for j in range(0, lenb)]
l.sort()
last = 0
first = 0

l0, l1 = [0] * lenb, [i for i in range(lenb)]
dic = dict(list(zip(l1, l0)))
dic[l[first][1]] += 1
length, lenl = 1, len(l)
while lenb > length:
    last = last + 1
    if 0 == dic[l[last][1]]:
        length += 1
    dic[l[last][1]] += 1

minnum, t = l[last][0] - l[first][0], 0
while 1:
    dic[l[first][1]] -= 1
    while dic[l[first][1]] != 0:
        first = first + 1
        dic[l[first][1]] -= 1

        if minnum > l[last][0] - l[first][0]:
            minnum = l[last][0] - l[first][0]
        if last == first:
            break
    first = first + 1
    last = last + 1
    if lenl <= last:
        break
    while dic[l[last][1]] != 0:
        dic[l[last][1]] += 1
        last = last + 1
        if lenl <= last:
            break

    if lenl <= last:
        break
    dic[l[last][1]] += 1

    if minnum > l[last][0] - l[first][0]:
        minnum = l[last][0] - l[first][0]
    if 0 == minnum:
        break


print(minnum)
