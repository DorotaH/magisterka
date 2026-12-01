a, b = map(int, input().split())

ans = a - 1

if a <= b:
    print(ans + 1)
else:
    print(ans)
