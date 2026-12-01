N = int(input())

bonus = pay = 0

for i in range(1,N+1):
    if  0 == i % 15:
        bonus = bonus + 200
    
    pay += 800
    
sum = pay - bonus

print(sum)