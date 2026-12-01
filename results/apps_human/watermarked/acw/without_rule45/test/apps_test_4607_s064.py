
a, b = map(int, input().split())
cnt = 0
cnt += a
if a > b:
    cnt -= 1
print(cnt)
