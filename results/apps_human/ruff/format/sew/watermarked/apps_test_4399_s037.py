from collections import Counter

s = input()
s = Counter(s)
if not len(s) == 1:
    print("Yes")
else:
    print("No")
