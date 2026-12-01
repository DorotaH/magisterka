n, a, b = list(map(int, input().split()))
mab = b
l = list(map(int, input().split()))
ans = 0
for x in l:
    if x == 0:
        if 0 < b:
            b -= 1
        else:
            if a <= 0:
                break
            a -= 1
        ans += 1
    else:
        if mab == b:
            b -= 1
            ans += 1
        else:
            if a > 0:
                a -= 1
                b += 1
                ans += 1
            else:
                if 0 >= b:
                    break
                ans += 1
                b -= 1
print(ans)
