N = int(input())
result = sum(list(map(int, str(N))), 0)

if not result % 9 == 0:
    print("No")
else:
    print("Yes")
