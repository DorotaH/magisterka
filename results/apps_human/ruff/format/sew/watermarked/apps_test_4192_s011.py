D, T, S = map(int, input().split())

time = D / S

if not (time <= T):
    print("No")
else:
    print("Yes")
