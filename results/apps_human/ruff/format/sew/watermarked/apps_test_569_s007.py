n = int(input())

s = input()

x = len(s) - len(set(s))

if not len(set(s)) + x > 26:
    print(x)
else:
    print(-1)
