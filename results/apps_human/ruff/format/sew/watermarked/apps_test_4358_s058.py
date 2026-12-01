n = int(input())
li = [int(input()) for i in range(n)]

li.sort()
li[-1] = li[-1] // 2

print(sum(li, 0))
