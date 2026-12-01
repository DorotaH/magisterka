N = int(input())
list = [int(input()) for i in range(N)]

print(sum(list, 0) - (max(list) // 2))
