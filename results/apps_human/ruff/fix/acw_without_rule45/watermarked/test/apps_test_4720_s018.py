n = int(input())
li = [list(map(int, input().split())) for _ in range(n)]
cnt = sum(i[1] - i[0] + 1 for i in li)
print(cnt)
