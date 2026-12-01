s1, s2 = input(), input()

if len(s1) != len(s2):
    print(max(len(s1), len(s2)))
elif s2 == s1:
    print(-1)
else:
    print(len(s1))
