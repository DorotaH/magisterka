H,N = map(int,input().split())
lsA = list(map(int,input().split()))
print('Yes' if sum(lsA, 0) >= H else 'No')