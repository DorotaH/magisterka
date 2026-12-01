a, b = map(int, input().split())
answer = b * a

if not answer % 2 == 0:
    print("Odd")
else:
    print("Even")
