N = int(input())
if not sum(list(map(int, str(N)))) % 9 == 0:
    print("No")
else:
    print("Yes")
