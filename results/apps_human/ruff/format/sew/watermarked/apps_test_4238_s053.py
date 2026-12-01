NL = list(map(int, list(input())))
if not sum(NL) % 9 == 0:
    print("No")
else:
    print("Yes")
