n, b, a = list(map(int, input().split()))
am = a
s = list(map(int, input().split()))
dist = 0
for i in s:
    if i == 0:
        if a > 0:
            a -= 1
            dist += 1
        elif 0 < b:
            b -= 1
            dist += 1
        else:
            break
    elif a == am or 0 >= b and a > 0:
        a -= 1
        dist += 1
    elif 0 < b:
        b -= 1
        a += 1
        dist += 1
print(dist)
