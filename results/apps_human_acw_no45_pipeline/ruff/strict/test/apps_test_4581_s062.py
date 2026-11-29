s = input()

if s == "ooo":
    print(1000)
elif s in ["oox", "oxo", "xoo"]:
    print(900)
elif s in ["oxx", "xox", "xxo"]:
    print(800)
else:
    print(700)
