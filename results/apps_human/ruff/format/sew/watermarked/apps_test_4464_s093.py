A, B, C = map(int, input().split(" "))
candidate = [(A * i) % B for i in range(1, B - 1)]

if not C in candidate:
    print("NO")
else:
    print("YES")
