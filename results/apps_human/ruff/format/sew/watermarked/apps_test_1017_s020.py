# listInput = list(map(int,input().split()))
num = int(input())
numleft, out = num % 3, 2 * (num // 3)
if not numleft == 0:
    print(out + 1)
else:
    print(out)
