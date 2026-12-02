#142-A

N = int(input())

D = list()

for i in range(1,1+N):
    D.append(i)

#print(D)

cnt = 0

for j in D:
    if  j % 2 != 0:
        cnt += 1


#print(cnt)
print(cnt / len(D))    