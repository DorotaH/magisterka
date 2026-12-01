n, d = map(int, input().split())
for i in range(n):
    if 0 == i % 2:
        print(0, end="")
    else:
        print(1, end="")
