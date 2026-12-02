I = [int(i) for  i in  input().split()]
conf = I[0]
friend = I[1]
answer = list()
ans=""
mod=conf%friend
for  i in  range(friend): answer.append(int((conf-mod)/friend))
for  i in  range(mod): answer[i]+=1
for  i in  range(friend): ans+=str(answer[i])+" "
print(ans[:-1])
