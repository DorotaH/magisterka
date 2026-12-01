a, b, t = map(int, input().split())
time = t + 0.5
num = 0
cnt = 1
mtime = a * cnt
while float(mtime) < time:
    num += b
    cnt += 1
    mtime = a * cnt
print(num)
