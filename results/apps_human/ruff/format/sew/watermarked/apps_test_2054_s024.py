T = int(input())
for _ in range(T):
    a, b = input().split()
    a = int(a)
    b = int(b)
    if not min(a, b) * 2 <= max(a, b):
        print(int((a + b) / 3))
    else:
        print(min(a, b))
