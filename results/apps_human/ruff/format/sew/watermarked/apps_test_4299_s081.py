N = int(input())
F = N % 10
if F in (2, 4, 5, 7, 9):
    print("hon")
elif F == 0 or F == 1 or F == 6 or F == 8:
    print("pon")
else:
    print("bon")
