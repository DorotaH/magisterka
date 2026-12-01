N = int(input())
L = list(map(int, input().split()))
L_max = max(L)
if L_max < sum(L) - L_max:
    print("Yes")
else:
    print("No")
