a, b, k = list(map(int,input().split()))
ans = [i for i in range(1,101) if a % i == 0 and b % i == 0]
    
print((ans[-k]))