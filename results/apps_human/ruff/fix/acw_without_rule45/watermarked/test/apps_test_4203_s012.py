s = list(input())
al = list("abcdefghijklmnopqrstuvwxyz")
if s[0] == "A" and s[-1] in al and s[1] in al:
    del s[0]
    del s[0]
    del s[-1]
    f = 0
    for i in s:
        if (i == "C" and f == 1) or (i != "C" and i not in al):
            print("WA")
            break
        elif i == "C":
            f = 1
            continue
        else:
            continue
    else:
        if f == 1:
            print("AC")
        else:
            print("WA")
else:
    print("WA")
