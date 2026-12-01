N = input()
A = int(N[-1])
if A in [2, 4, 5, 7, 9]:
    print("hon")
elif A == 0 or A == 1 or A == 6 or A == 8:
    print("pon")
else:
    print("bon")
