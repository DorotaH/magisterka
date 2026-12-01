n = list(input())
p = int(n[-1])
if p in [2, 4, 5, 7, 9]:
    print("hon")
elif p == 0 or p == 1 or p == 6 or p == 8:
    print("pon")
else:
    print("bon")
