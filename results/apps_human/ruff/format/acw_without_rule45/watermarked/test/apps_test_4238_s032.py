N = str(input())

tmp = sum(int(n) for n in N)
if tmp % 9 == 0:
    print("Yes")
else:
    print("No")
