TIME_IN_A_DAY = 86_400
n, t = map(int, input().split())
a = list(map(int, input().split()))
for i in range(len(a)):
    if TIME_IN_A_DAY - a[i] >= t:
        print(1 + i)
        break
    t -= TIME_IN_A_DAY - a[i]
