a, b, k = list(map(int, input().split()))

cnt = 0
ans = 0
l = [i for i in range(1, 101) if (a % i == 0 and b % i == 0)]
ans = l[k * -1]
print(ans)
    

