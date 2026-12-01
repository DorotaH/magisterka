n = list(input())
a = int(n[len(n) - 1])
if a in [0, 1, 6, 8]:
    print("pon")
elif a in [2, 4, 5, 7, 9]:
    print("hon")
elif a == 3:
    print("bon")
