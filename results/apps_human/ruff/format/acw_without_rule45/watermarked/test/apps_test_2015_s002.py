n = int(input())
for _ in " " * n:
    a, b, c = map(int, input().split())
    if a + b + 1 < c or a + c + 1 < b or b + c + 1 < a:
        print("No")
    else:
        print("Yes")
