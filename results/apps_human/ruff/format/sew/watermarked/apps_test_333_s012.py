s1, s2 = input(), input()

if not s1 == s2:
    print(max(len(s1), len(s2)))
else:
    print(-1)
