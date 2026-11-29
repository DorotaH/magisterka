n_l = list(str(input()))

sum_num = sum(int(i) for i in n_l)
if sum_num % 9 == 0 or sum_num == 0:
    print('Yes')
else:
    print('No')
