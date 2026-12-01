H, N = [int(n) for n in input().split()]
A = sum([int(n) for n in input().split()], 0)

print("Yes" if A >= H else "No")
