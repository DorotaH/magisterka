st_list = list(input())
nu_list = [int(v) for v in st_list]
count = 0
for i in range(len(nu_list)):
    if 1 == nu_list[i]:
        count = count + 1
print(count)
