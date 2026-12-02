n,k,q = map(int,input().split())
count_dict = dict.fromkeys(range(1, n + 1), 0)
for  i in  range(q):
    seikaisha = int(input())
    if seikaisha not in count_dict:
        count_dict[seikaisha] = 0
    else:
        count_dict[seikaisha] +=1
count_dict_sorted = sorted(count_dict.items(), key=lambda  x:x[0])
# print(type(count_dict_sorted))
# print(count_dict_sorted)
for  i, j in  count_dict_sorted:
    if not k + j-q >0:
        print('No')
    else:
        print('Yes')
