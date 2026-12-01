t = int(input())
for _ in range(t):
    s = input()
    if s != len(s) * s[0]:
        print(''.join(sorted(s)))
    else:
        print(-1)
