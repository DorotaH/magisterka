N = input()
num = list(map(int, input().split(' ')))
max_num = max(num)
num.remove(max_num)
num_sum = sum(i for i in num)
if num_sum > max_num:
    print('Yes')
else:
    print('No')
