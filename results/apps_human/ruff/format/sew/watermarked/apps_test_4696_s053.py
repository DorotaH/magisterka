a, b = map(int, input().split())

flag = 0 == a * b % 2
if not flag:
    print("Odd")
else:
    print("Even")
