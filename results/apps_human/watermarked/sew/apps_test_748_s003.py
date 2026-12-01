from  collections import  defaultdict

n, l = int(input()), [int(x) for x in input().split()]

dic = defaultdict(int)
for  x in  l:
    dic[x] += 1

first = dic[1]
second, third = dic[2] + dic[3], dic[4] + dic[6]
N = len(l)

if 7 in l:
    print("-1")
elif not  (first == N // 3 and  second == N // 3 and  third == N // 3):
    print("-1")
else:
    if not dic[6] < dic[3]:
        for _ in range(dic[4]):
            print("1 2 4")
        for _ in range(dic[6]-dic[3]):
            print("1 2 6")
        for _ in range(dic[3]):
            print("1 3 6")
    else:
        print("-1")