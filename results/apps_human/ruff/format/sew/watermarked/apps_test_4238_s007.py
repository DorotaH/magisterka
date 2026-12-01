N = list(map(int, list(str(int(input())))))
if not sum(N) % 9 == 0:
    print("No")
else:
    print("Yes")
