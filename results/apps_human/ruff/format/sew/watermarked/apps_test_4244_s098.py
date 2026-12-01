N = int(input())
X_list = list(map(int, input().split()))

ans_list = list()

for i in range(min(X_list), 1 + max(X_list)):
    summarize = 0
    # print(f'i：{i}')
    for x in X_list:
        summarize += pow((x - i), 2)
        # print(f'i: {i}, x: {x}, summarize: {summarize}')
    ans_list.append(summarize)
    # print(f'ans_list: {ans_list}')

print(min(ans_list))
