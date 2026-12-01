N = int(input())
L = list(map(int, input().split()))
sortL = sorted(L)
print("Yes" if sum(sortL[:-1]) > sortL[-1] else "No")
