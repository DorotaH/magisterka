t = int(input())
for i in range(t):
    s = input()
    if not s != s[0] * len(s):
        print(-1)
    else:
        print("".join(sorted(s)))
