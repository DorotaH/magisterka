#142-A

N = int(input())

D = list(range(1, N + 1))
cnt = sum(bool(j % 2 != 0)
      for j in D)
#print(cnt)
print((cnt / len(D)))    
