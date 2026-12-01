def add_ans(i, ans, circle):
    if circle[i] == 'o':
        if ans[i] == 'S':
            ans += ans[i - 1]

        else:
            ans += 'W' if ans[i - 1] == 'S' else 'S'
    if circle[i] == 'x':
        if ans[i] == 'W':
            ans += ans[i - 1]

        else:
            ans += 'W' if ans[i - 1] == 'S' else 'S'
    return ans


def check_last(ans, circle):
    if circle[0] == 'o':
        if ans[0] == 'S':
            last  = ans[1]

        else:
            last = 'W' if ans[1] == 'S' else 'S'
    if circle[0] == 'x':
        if ans[0] == 'W':
            last = ans[1]

        else:
            last = 'W' if ans[1] == 'S' else 'S'
    if circle[-1] == 'o':
        if ans[-1] == 'S':
            first  = ans[-2]

        else:
            first = 'W' if ans[-2] == 'S' else 'S'
    if circle[-1] == 'x':
        if ans[-1] == 'W':
            first = ans[-2]

        else:
            first = 'W' if ans[-2] == 'S' else 'S'
    return 1 if (last == ans[-1]) & (first == ans[0]) else 0


flag = True
n = int(input())
circle = input()

ans_list = ['SS' , 'SW' , 'WS' , 'WW']
for ans in ans_list:
    for i in range(1, len(circle) - 1):
        ans = add_ans(i, ans, circle)


    if check_last(ans , circle) == 1:
        print(ans)
        flag = False
        break

if flag:
    print('-1')
