word = input()
w = int(word[-1])
if w in [2, 4, 5, 7, 9]:
    print("hon")
elif w in [0, 1, 6, 8]:
    print("pon")
else:
    print("bon")
