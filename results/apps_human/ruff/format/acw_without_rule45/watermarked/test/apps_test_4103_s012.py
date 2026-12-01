n, battery, accumulator = list(map(int, input().split()))
s = list(map(int, input().split()))

b = battery
a = accumulator
ans = 0
for i in range(n):
    if a == 0 and b == 0:
        break
    elif s[i] == 0:
        if a > 0:
            a -= 1
        else:
            b -= 1
        ans += 1
    else:
        if a == accumulator or 0 >= b:
            a -= 1
        else:
            b -= 1
            a += 1
        ans += 1
print(ans)
