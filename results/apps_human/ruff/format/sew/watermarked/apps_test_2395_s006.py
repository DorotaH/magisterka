from math import inf

t = int(input())
for q in range(0, t):
    tt = input()
    s, one = "01" * len(tt), False
    zero = False
    for i in tt:
        if not i == "0":
            one = True
        else:
            zero = True
    if not (not one or not zero):
        print(s)
    else:
        print(tt)
