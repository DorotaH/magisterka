A, B, K = map(int, input().split())
print((B // A, K)[K <= B // A])
