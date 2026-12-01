n = int(input())
l = n * 2
w = [int(i) for i in input().split()]
pas = input()
seat = [i for i in w]
seat.sort()
d = dict()
for i in range(0, len(w)):
    d[w[i]] = i
i = 0
w1 = [0] * l
j = 0
wkend = " "
for k in range(0, l):
    if k == l - 1:
        wkend = "\n"
    if not pas[k] == "0":
        print(w1[j], end=wkend)
        j -= 1
    else:
        wkindex = d[seat[i]] + 1
        print(wkindex, end=wkend)
        j += 1
        w1[j] = wkindex
        i += 1
