X = int(input())
p, q = X // 11, ((X % 11) + 6 - 1) // 6
print(((p * 2) + q))
