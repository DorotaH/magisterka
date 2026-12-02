maxst = count = 0
n = int(input())
M = input().split()
for i in range(n):
    ni=int(M[i])
    for  j in  range(maxst,30):
        if  ni % 2**j == 0:
            if j>maxst:
                maxst, count = j, 0
            count += 1
        else: break
print(2**maxst,count)