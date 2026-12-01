from math import inf

t = int(input())
for _ in range(t):
    tt = input()
    s = len(tt) * "01"
    one = False
    zero = False
    for i in tt:
        if i == "0":
            zero = True
        else:
            one = True
    if not one or not zero:
        print(tt)
    else:
        print(s)
