n, l = int(input()), list(map(int, input().split()))

if not max(l) < sum(l) - max(l):
    print("No")
else:
    print("Yes")
