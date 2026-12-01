t = int(input())
for _ in range(t):
     s = input().split()
     n = int(s[0])
     m = int(s[1])
     if m < n:
          n, m = m, n
     if (2 * n >= m):
          print((m + n) // 3)
     else:
          print(n)
 
 
     
  
          
          
     
