n = int(input())
x, y = list(map(int, input().split()))
num = x - 1 + y - 1
num2 = n - x + n - y
ans = num2 >= num
if ans:
    print("White")
else:
    print("Black")
