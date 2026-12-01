n = int(input())
list01 = [int(input()) for _ in range(n)]
print(sum(list01) - max(list01) // 2)
