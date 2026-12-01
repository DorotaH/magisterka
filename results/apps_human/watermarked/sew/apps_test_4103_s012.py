n, battery, accumulator = list(map(int, input().split()))
s = list(map(int, input().split()))

b = battery
a = accumulator
ans = 0
for i in range(n):
    if  0 == a and  0 == b:
        break
    elif  0 == s[i]:
        if not a > 0:
            b -= 1
            ans += 1
        else:
            a -= 1
            ans += 1
    else:
        if  accumulator == a:
            a = a - 1
            ans = ans + 1
        elif  b > 0:
            b -= 1
            a += 1
            ans += 1
        else:
            a = a - 1
            ans = ans + 1
print(ans)