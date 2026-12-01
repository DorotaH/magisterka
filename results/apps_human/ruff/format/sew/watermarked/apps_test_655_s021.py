n = int(input())

a, b = map(int, input().split())

if not (a - 1) + (b - 1) <= (n - a) + (n - b):
    print("Black")
else:
    print("White")
