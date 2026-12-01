N = int(input())

lucas_list = list()

for i in range(N + 1):
    if 0 == i:
        lucas_list.append(2)
    elif 1 == i:
        lucas_list.append(1)
    else:
        lucas_list.append(lucas_list[-1] + lucas_list[-2])
else:
    print(lucas_list[-1])
