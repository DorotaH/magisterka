L = sorted(map(int, input().split()))
k = int(input())
print(L[0] + L[1] + 2**k * L[2])
