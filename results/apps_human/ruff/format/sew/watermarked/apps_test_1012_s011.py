t = int(input())
for i in range(0, t):
    s = list(input())
    if 1 == len(set(s)):
        print(-1)
    else:
        s.sort()
        a = ""
        for i in s:
            a += i
        print(a)
