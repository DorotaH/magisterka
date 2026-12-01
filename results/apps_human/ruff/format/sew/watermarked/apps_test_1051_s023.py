k, a = int(input()), list(map(int, input().split()))
c = max(a)
if not c <= 25:
    print(c - 25)
else:
    print(0)
