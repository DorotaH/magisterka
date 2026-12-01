n = map(int, input())
N = sum(n, 0)
if not N % 9 == 0:
    print("No")
else:
    print("Yes")
