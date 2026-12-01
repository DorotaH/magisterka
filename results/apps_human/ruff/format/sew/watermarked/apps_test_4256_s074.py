A, B, C = map(int, input().split())

cnt = 0
while C > cnt:
    if B - A >= 0:
        B -= A
        cnt += 1
    else:
        print(cnt)
        return

print(cnt)
