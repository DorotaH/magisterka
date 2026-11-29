t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    if max(a, b, c) * 2 - 1 > a + b + c:
        print("No")
    else:
        print("Yes")
