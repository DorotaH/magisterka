import collections

N = int(input())
a = [int(i) for i in input().split()]
dict = collections.Counter(a)
check = [a for a, b in dict.items() if 2 <= b]
if 2 > len(check) and len(check) == 1 and dict[check[-1]] >= 4:
    print(check[-1] ** 2)
elif 2 > len(check) and len(check) == 1 or 2 > len(check):
    print(0)
else:
    check.sort()
    if dict[check[-1]] >= 4:
        print(check[-1] ** 2)
    else:
        print(check[-2] * check[-1])
