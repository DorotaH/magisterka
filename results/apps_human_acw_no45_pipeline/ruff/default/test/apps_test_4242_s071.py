a, b, k = [int(x) for x in input().split()]

a_list, b_list = [], []

a_list.extend(ai for ai in range(1, a + 1) if a % ai == 0)
b_list.extend(bi for bi in range(1, 1 + b) if b % bi == 0)
list_ = [b for b in b_list if b in a_list]
print(list_[-k])
