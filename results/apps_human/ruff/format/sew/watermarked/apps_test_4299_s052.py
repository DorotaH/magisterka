n = int(input())
a = n % 10
if a in (2, 4, 5, 7, 9):
    print("hon")
elif a == 0 or a == 1 or a == 6 or a == 8:
    print("pon")
else:
    print("bon")
