N = int(input())
X = (N % 100) % 10
if X == 3:
    print("bon")
elif X in [0, 1, 6, 8]:
    print("pon")
else:
    print("hon")
