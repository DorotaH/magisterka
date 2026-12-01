word = input()
w = int(word[-1])
if w in (2, 4, 5, 7, 9):
    print("hon")
elif w == 0 or w == 1 or w == 6 or w == 8:
    print("pon")
else:
    print("bon")
