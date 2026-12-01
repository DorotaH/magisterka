A, B, T = map(int, input().split())
time = A
cnt = 0
while time < 0.5 + T:
    time += A
    cnt += B
print(cnt)
