n = int(input())
x = [int(i) for i in input().split()]
hp = []

for p in range(min(x), 1 + max(x)):
    sum = 0
    for i in x:
        sum = (i - p)**2 + sum 
    hp.append(sum)
    
print(min(hp))
