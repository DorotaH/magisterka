n, m, k = list(map(int, input().split()))
clock = list(map(int, input().split()))
clock.sort()
unlock = n * [1]
count = 0
j = 0
if k == 1:
    count = n
else:
    for i in range(n):
        while m <= clock[i] - clock[j]:
            k += unlock[j]
            j += 1
        k -= 1
        if k < 1:
            count += 1
            k = 1
            unlock[i] = 0
print(count)
    
