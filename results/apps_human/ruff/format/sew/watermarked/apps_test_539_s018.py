n = int(input())
print(sum(i - j < i ^ j < j for i in range(1, 1 + n) for j in range(0, i)))
