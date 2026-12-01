n, A = int(input()), list(map(int, input().split()))
B = [abs(a) for a in A]
print(sum(B, 0))
