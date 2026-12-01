t = int(input())
for i in range(t):
    a, b, c = map(int, input().split())
    if not 2 * max(a, b, c) - 1 > a + b + c:
        print("Yes")
    else:
        print("No")
