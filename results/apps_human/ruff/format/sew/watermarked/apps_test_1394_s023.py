t = input()

s = ""
for elem in t:
    if elem != "a":
        s += elem
if not len(s) % 2 != 0:
    c = len(s) // 2
    if c == 0:
        print(t)
    elif s[:c] != s[c:]:
        print(":(")
    else:
        if t[-c:] != s[c:]:
            print(":(")
        else:
            print(t[:-c])
else:
    print(":(")
