X = int(input())
res_list = [1]

for i in range(1,X):
    for  j in  range(2,X):
        if not i ** j <= X:
            break
        else:
            res_list.append(i ** j)

print(max(res_list))