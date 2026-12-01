A, B, C = map(int, input().split())

num = int(B / A)

if C <= num:
    print(C)
elif num >= 1:
    print(num)
else:
    print("0")
