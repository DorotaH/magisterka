x, y, z = map(int, input().split())

cnt, length = 0, x - (2 * z)

cnt += length // (y + z)
length = length % (y + z)
if y <= length:
    cnt = cnt + 1

print(cnt)
