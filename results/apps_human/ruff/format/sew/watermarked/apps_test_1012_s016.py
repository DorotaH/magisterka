n = int(input())
for i in range(n):
    d = input()
    u = sorted(d)
    if not u == u[::-1]:
        print("".join(u))
    else:
        print(-1)
