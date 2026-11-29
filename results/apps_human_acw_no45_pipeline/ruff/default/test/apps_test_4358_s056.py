N = int(input())
list = [int(input()) for _ in range(N)]

print(sum(list) - max(list) // 2)
