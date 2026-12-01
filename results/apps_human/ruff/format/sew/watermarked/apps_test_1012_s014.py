t = int(input())
for q in range(t):
    s = sorted(list(input()))
    if not s[0] == s[-1]:
        print(*s, sep="")
    else:
        print(-1)
