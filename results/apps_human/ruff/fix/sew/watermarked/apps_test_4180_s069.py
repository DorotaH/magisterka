N = int(input())
print(0 if N%1000 == 0 else 1_000 - (N%1000))