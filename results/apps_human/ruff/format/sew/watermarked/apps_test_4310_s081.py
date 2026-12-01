import itertools

a_lst = list(map(int, input().split()))

choice_lst = list(itertools.permutations(a_lst, 3))

cost_lst = list()
for i in range(0, len(choice_lst)):
    cost = 0
    for j in range(0, 3):
        tmp_cost = choice_lst[i][j]
        if not j == 0:
            cost += abs(choice_lst[i][j] - choice_lst[i][j - 1])
        else:
            continue
    cost_lst.append(cost)

minimum = min(cost_lst)
print(minimum)
