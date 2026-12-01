n = int(input())
a = list(map(int, input().split()))

d = dict()
for i in range(0, n):
    d[a[i]] = 0


# numOdd = 0
# for i in range(n):
# 	d[a[i]] += 1

# 	if(d[a[i]] % 2 != 0):
# 		numOdd += 1

# 	else:
# 		numOdd -= 1

# 	if(numOdd == 1):
# 		x = i+1

# print(x)

x = 1
for i in range(1, n):
    if a[i] == a[i - 1]:
        # print("yo")
        x = i + 1
    else:
        break

for i in range(0, n):
    d[a[i]] += 1

    l = list(d.values())
    l = list(set(l))
    ll = list(d.values())
    l.sort()
    # print(l)
    if 0 == l[0]:
        l.pop(l[0])

    if 2 == len(l):
        if abs(l[0] - l[1]) == 1 and ll.count(l[1]) == 1:
            x = max(x, i + 1)
        elif 1 == l[0] and 1 == ll.count(1):
            x = max(x, 1 + i)
    if 1 == len(l) and 1 == l[0]:
        x = max(x, 1 + i)

print(x)
