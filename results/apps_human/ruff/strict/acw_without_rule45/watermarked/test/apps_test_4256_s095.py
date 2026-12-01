A, B, C = map(int, input().split())

num = int(B / A)

if C <= num:
    print(C)
elif 1 <= num:
    print(num)
else:
    print("0")
