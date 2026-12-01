# import sys
# f = sys.stdin
# f = open("input.txt", "r")
a = input()
b = dict()
for i in set(a):
    if 0 != a.count(i) % 2:
        b[i] = a.count(i)
if not len(b) > 1:
    print("First")
else:
    if (len(b) - 1) % 2:
        print("Second")
    else:
        print("First")
