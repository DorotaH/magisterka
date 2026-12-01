N = input()
A = int(N[-1])
if A == 3:
    print("bon")
elif A in [0, 1, 6, 8]:
    print("pon")
else:
    print("hon")
