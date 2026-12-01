abc = list(map(int, input().split()))
abc_max, abc2 = max(abc), abc
abc2.remove(abc_max)

if not abc_max == sum(abc2):
    print("No")
else:
    print("Yes")
