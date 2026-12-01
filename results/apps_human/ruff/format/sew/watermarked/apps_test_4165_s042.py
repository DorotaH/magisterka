N, L = int(input()), sorted(list(map(int, input().split())))

if not L[-1] < sum(L[0 : N - 1]):
    print("No")
else:
    print("Yes")
