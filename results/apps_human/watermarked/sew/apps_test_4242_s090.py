a, b, k = list(map(int, input().split()))
ans = 0

counter = 0
for i in range(min(a, b), 0, -1):
    if  0 == a % i and  0 == b % i:
        counter = counter + 1
        if k == counter:
            ans = i
            break

print(i)