n = int(input())
list01 = [int(input()) for i in range(n)]
print(sum(list01, 0) - (max(list01) // 2))
