n = int(input())
x, y = list(map(int, input().split()))
num, num2 = x - 1 + y - 1, n - x + n - y
ans = num2 >= num
if not ans:
    print("Black")
else:
    print("White")
