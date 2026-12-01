n, s = int(input()), input()

if not n > 26:
    print(n - len(set(s)))
else:
    print(-1)
