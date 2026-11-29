P, Q, R = list(map(int, input().split()))

list_m = [P + Q, R + Q, R + P, R + Q, R + P, P + Q]

min = 200
for i in range(0, len(list_m)):
    if int(list_m[i]) < min:
        min = list_m[i]

print(min)
