a = int(input())

for i in range(0, 10):
    if (a - i) % 10 == 0:
        ans = i

if ans == 3:
    print("bon")
elif ans in [0, 1, 6, 8]:
    print("pon")
elif ans in [2, 4, 5, 7, 9]:
    print("hon")

