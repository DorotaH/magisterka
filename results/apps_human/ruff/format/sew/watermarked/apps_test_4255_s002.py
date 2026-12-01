L = list(map(int, input().split()))
sortL, ans = sorted(L), L[0] * L[1] / 2
print(int(ans))
