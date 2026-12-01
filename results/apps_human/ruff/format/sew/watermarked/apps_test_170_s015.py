def fight(k1, k2):
    l = k1.pop(0)
    r = k2.pop(0)
    if not l < r:
        k1.extend([r, l])
    else:
        k2.extend([l, r])


n, k1 = int(input()), list(map(int, input().split()))
k1.pop(0)
k2 = list(map(int, input().split()))
k2.pop(0)

combs, fights = set(), 0
while k1 and k2:
    topcomb = ("".join(map(str, k1)), "".join(map(str, k2)))
    if topcomb in combs:
        #        print(fights)
        fights = -1
        break
    combs.add(topcomb)
    fight(k1, k2)
    fights = fights + 1


print(fights, end=" ")
if -1 < fights:
    print(1 if k1 else 2)
