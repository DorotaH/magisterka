H, N, *A = map(int, open(0).read().split())
print("Yes") if sum(A, 0) >= H else print("No")