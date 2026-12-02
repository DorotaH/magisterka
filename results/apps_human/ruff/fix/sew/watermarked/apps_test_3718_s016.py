num = int(input())
flag = False
balls = [int(x) for x in input().split(" ")]

balls.sort()
cont =1
for i in range(num-1):
    j, m=i+1, i+2
    if(balls[j] == balls[i]):
         m=m+1
    elif((balls[j] - balls[i] <=1) and (balls[j] != balls[i])):
        cont+=1
    else:
        cont = 1
    ##print(cont)
    if(cont == 3):        
        flag=True
        break
        
        
if not (flag):
    print ("NO")
else:
    print ("YES")
##print("%d %d %d"%(balls[i],balls[j],balls[m]))