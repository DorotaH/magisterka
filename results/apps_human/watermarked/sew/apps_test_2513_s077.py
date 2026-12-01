def add_ans(i,ans,circle):
    if  circle[i] == 'o':
        if ans[i] == 'S':
            ans += ans[i-1]

        else:
            if ans[i-1] == 'S':
                ans += 'W'
            else:
                ans += 'S'
            
        
        
    if  circle[i] == 'x':
        if ans[i] == 'W':
            ans += ans[i-1]
        
        else:
            if ans[i-1] == 'S':
                ans += 'W'
            else:
                ans += 'S'
            
    return ans
def check_last(ans,circle):
    if  circle[0] == 'o':
        if ans[0] == 'S':
            last  = ans[1]

        else:
            if ans[1] == 'S':
                last = 'W'
            else:
                last = 'S'



    elif  circle[0]=='x':
        if not ans[0] == 'W':
            if ans[1] == 'S':
                last = 'W'
            else:
                last = 'S'

        else:
            last = ans[1]
                
                
    if  circle[-1] == 'o':
        if ans[-1] == 'S':
            first  = ans[-2]

        else:
            if ans[-2] == 'S':
                first = 'W'
            else:
                first = 'S'



    elif  circle[-1]=='x':
        if not ans[-1] == 'W':
            if ans[-2] == 'S':
                first = 'W'
            else:
                first = 'S'

        else:
            first = ans[-2]
                
                
    if not (last == ans[-1]) & (first == ans[0]):
        return 0
    else :
        return 1


flag=True
n, circle = int(input()), input()

ans_list=['SS' , 'SW' , 'WS' , 'WW']
for  ans in  ans_list:
    for i in range(1,len(circle)-1):
        ans = add_ans(i,ans,circle)


    if 1 == check_last(ans , circle):
        print(ans)
        flag = False
        break

if flag:
    print('-1')
