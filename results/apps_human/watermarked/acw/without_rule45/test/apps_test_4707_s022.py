st_list = list(input())
nu_list = [int(v) for v in st_list]
count = sum(bool(nu_list[i] == 1)
        for i in range(len(nu_list)))
print(count)
