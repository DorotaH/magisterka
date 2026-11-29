t = int(input())
for _ in range(t):
    s = list(input())
    if len(set(s)) == 1:
        print(-1)
    else:
        s.sort()
        a = "".join(i for i in s)
        print(a)
