a, b = input().split()
if (1 < len(a)) or (len(b) > 1):
    print(-1)
else:
    print(int(a) * int(b))
