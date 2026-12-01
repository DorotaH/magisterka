N = int(input())
L = list(map(int, input().split()))

L = sorted(L)

if L[-1] < sum(L) - L[-1]:
    print("Yes")
else:
    print("No")
