n = int(input())
a = [input() for _ in range(n)]
k = sum(bool(int(a[i - 1]) != int(a[i]))
    for i in range(1, n))
print(k + 1)                
       
