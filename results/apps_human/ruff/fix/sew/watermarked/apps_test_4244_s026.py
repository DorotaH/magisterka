N = int(input())
X = list(map(int, input().split()))
small = 10000000
temp = 0
p_max = max(X)

for p in range(1, 1 + p_max):
  for  i in  range(N):
    temp+=pow((X[i] - p), 2)
    
  small = min(small, temp)
  
  temp=0
  
print(small)