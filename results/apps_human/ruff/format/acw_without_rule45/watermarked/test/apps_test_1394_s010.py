S = input()

a = S.count("a")
ls = a + (len(S) - a) // 2

s1 = S[:ls]
s2 = S[ls:]

if (len(S) - a) % 2 != 0 or "a" in s2:
    print(":(")
else:
    f = [t for t in s1 if t != "a"]
    if f != list(s2):
        print(":(")
    else:
        print(s1)
