s = input()
s1 = ""
a = 0
for i in s:
    if not i != "a":
        a += 1
    else:
        s1 += i

if not len(s1) % 2 != 0:
    s1 = s1[: len(s1) // 2]
    N = len(s)
    n = len(s1)
    if s[N - n :] == s1:
        print(s[: N - n])
    else:
        print(":(")
else:
    print(":(")
