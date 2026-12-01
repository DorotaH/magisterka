n = list(input())

for i in range(0, len(n) - 1):
    if n[i] == "a" or n[i] == "o" or n[i] == "u" or n[i] == "i" or n[i] == "e":
        ...
    elif n[i] == "n":
        ...
    else:
        if not (
            n[i + 1] == "a"
            or n[i + 1] == "o"
            or n[i + 1] == "u"
            or n[i + 1] == "i"
            or n[i + 1] == "e"
        ):
            print("NO")
            return
        else:
            pass

x = n[len(n) - 1]
if not (x == "a" or x == "o" or x == "u" or x == "i" or x == "e" or x == "n"):
    print("NO")
    return
else:
    pass

print("YES")
