s = input()
k = 0
s1 = ""
s2 = ["", "", ""]
for a in s:
    if a in ["a", "e", "i", "o", "u"]:
        s1 += a
        k = 0
    elif k + 1 == 3:
        s2[2] = a
        if s2[0] == s2[1] and s2[0] == s2[2]:
            k = 2
            s1 += a
        else:
            s1 = s1 + " " + a
            k = 1
            s2[0] = a
    else:
        s2[k] = a
        k += 1
        s1 += a
print(s1)
