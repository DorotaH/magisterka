[n] = [int(i) for i in input().split()]
li = [int(i) for i in input().split()]

ans = sum(i for i in li)
print(ans - n)
