import collections

N = int(input())
a = [int(i) for i in input().split()]
dict = collections.Counter(a)
check = [a for a, b in dict.items() if b >= 2]
if len(check) < 2 and len(check) == 1 and dict[check[-1]] >= 4:
    print(check[-1] ** 2)
elif (len(check) < 2 and len(check) == 1) or len(check) < 2:
    print(0)
else:
    check.sort()
    if dict[check[-1]] >= 4:
        print(check[-1] ** 2)
    else:
        print(check[-2] * check[-1])
