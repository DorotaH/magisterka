A, B, T = map(int, input().split())

cnt = 0
while A <= T:
    cnt += B
    T -= A
print(cnt)
