N, N_List = int(input()), list(map(int, input().split()))
NR_List = [i // 400 for i in N_List]
Number_NRD, Number_NRU = (
    len(set([i for i in NR_List if i < 8])),
    len([i for i in NR_List if i >= 8]),
)
max_p, min_p = Number_NRD + Number_NRU, (Number_NRD, 1)[Number_NRD == 0]
print(str(min_p) + " " + str(max_p))
