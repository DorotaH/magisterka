N, L = int(input()), sorted(list(map(int, input().split())))

# print(L[-1],sum(L[:-1]))

if not L[-1] < sum(L[:-1]):
    print("No")
else:
    print("Yes")
