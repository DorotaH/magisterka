n,m = map(int, input().split())

dic = dict()

for i in range(0, n):
    k_list=[int(i) for i in input().split()]
    k, a_list=k_list[0], k_list[1:]
    
    for  j in  a_list:
        if not j in dic:
            dic[j]=1
        else:
            dic[j]+=1
            
value_list = list(dic.values())
ans = value_list.count(n)

print(ans)