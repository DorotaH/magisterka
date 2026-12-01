a, b = input().split()
if not ((len(a) > 1) or (len(b) > 1)):
    print(int(a) * int(b))
else:
    print(-1)
