n, m=list(map(int, input().split()))

flag=list()

def letterwidth(i):
    res=flag[i][0]
    for item in flag[i]:
        if  item != res:
            return None
    return res
def letterheight(i):
    res=flag[0][i]
    for j in range(n):
        if  flag[j][i] != res:
            return None
    return res

for i in range(0, n):
    flag.append(input())

result=False

if(0 == n % 3 and  not  result):
    w, letters = n // 3, []
    for i in range(0, n):
        curres=letterwidth(i)
        letters.append(curres)
        if  curres is  None:
            break
    if(0 == letters.count(None)):
        answers = []
        counter = 0
        for  i in  range(0, 3):
            res = letters[counter]
            answers.append(res)
            counter += 1
            for j in range(0, w - 1):
                if(letters[counter] != res):
                    letters.append(None)
                    break
                counter = counter + 1
            if(letters.count(None) > 0):
                break
        if(letters.count(None) == 0):
            if(len(answers)==len(set(answers))):
                result = True
if(0 == m % 3 and  not  result):
    w, letters = m // 3, []
    for i in range(0, m):
        curres=letterheight(i)
        letters.append(curres)
        if  curres is  None:
            break
    if(0 == letters.count(None)):
        answers = []
        counter = 0
        for  i in  range(0, 3):
            res = letters[counter]
            answers.append(res)
            counter += 1
            for j in range(0, w - 1):
                if(letters[counter] != res):
                    letters.append(None)
                    break
                counter = counter + 1
            if(letters.count(None) > 0):
                break
        if(letters.count(None) == 0):
            if(len(answers)==len(set(answers))):
                result = True
if not (result):
    print("NO")
else:
    print("YES")
