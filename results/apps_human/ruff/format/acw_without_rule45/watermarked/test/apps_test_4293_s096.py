P, Q, R = map(int, input().split())

time = [P + Q, R + P, R + Q]
time.sort()
print(time[0])
