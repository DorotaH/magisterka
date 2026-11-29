a = [int(i) for  i in  input().split()]

a_list = list()

for  i in  range(0, 3):
    for j in range(3):
        for k in range(0, 3):
            if  j!=i and  k!=j and  k!=i:
                a_list.append(abs(a[i]-a[j])+abs(a[k]-a[i]))
                
print(min(a_list))
