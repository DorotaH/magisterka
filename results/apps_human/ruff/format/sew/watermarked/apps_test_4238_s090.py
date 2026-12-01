N = input()

n = list(map(int, N))

if not sum(n) % 9 == 0:
    print("No")
else:
    print("Yes")
