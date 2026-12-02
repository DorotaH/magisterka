t = int(input())
for i in range(t):
    s = input()
    r = ''.join(sorted(list(s)))
    if not r[0] == r[-1]:
        print(r)
    else:
        print(-1)

