s = input()

if s == "111":
    print(3)
elif s in ["110", "101", "011"]:
    print(2)
elif s in ["100", "010", "001"]:
    print(1)
else:
    print(0)
