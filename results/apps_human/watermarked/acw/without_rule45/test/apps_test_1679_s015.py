n = input()
a = list(map(str, input().split('0')))
ans = "".join(str(len(i)) for i in a)
print(ans)
