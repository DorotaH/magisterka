a = input()
a = list(a)
b = a[2:-1]
if a[0] == "A" and b.count("C") == 1:
    a.remove("A")
    a.remove("C")
    a_str = "".join(a)
    if a_str.islower():
        print("AC")
    else:
        print("WA")
else:
    print("WA")
