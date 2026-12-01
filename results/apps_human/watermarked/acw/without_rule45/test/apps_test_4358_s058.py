n = int(input())
li = [int(input()) for _ in range(n)]
li.sort()
li[-1] = li[-1] // 2

print(sum(li))
