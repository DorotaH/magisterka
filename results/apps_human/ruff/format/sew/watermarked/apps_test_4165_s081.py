N, L = int(input()), sorted(list(map(int, input().split())))

m, s = L[-1], sum(L[:-1])

if m < s:
    print("Yes")
else:
    print("No")
