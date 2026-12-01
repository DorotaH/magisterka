a, b, c = map(int, input().split())
if not sum([a, b, c]) == max(a, b, c) * 2:
    print("No")
else:
    print("Yes")
