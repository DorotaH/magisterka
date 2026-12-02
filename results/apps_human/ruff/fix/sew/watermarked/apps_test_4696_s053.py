a, b = map(int, input().split())

flag = (a*b %2 == 0)
if not flag:
    print("Odd")
else:
    print("Even")