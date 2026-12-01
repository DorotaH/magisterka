T = int(input())
for t in range(T):
    a, b, c = map(int, input().split())
    if not max(a, b, c) > a + b + c - max(a, b, c) + 1:
        print("Yes")
    else:
        print("No")
