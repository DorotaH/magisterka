N = int(input())

p = list()

for i in range(N):
    p.append(int(input()))
    
p.sort()
p.reverse()

p[0] //= 2

print(sum(p))