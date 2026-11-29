a, b, c=map(int, input().split())
for i in range(1, 1 + b):
        if  a * i%b==c:
                print("YES")
                return
                
print("NO")