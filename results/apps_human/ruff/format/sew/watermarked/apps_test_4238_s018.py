n_l = list(str(input()))

sum_num = 0
for i in n_l:
    sum_num += int(i)

if not (sum_num % 9 == 0 or sum_num == 0):
    print("No")
else:
    print("Yes")
