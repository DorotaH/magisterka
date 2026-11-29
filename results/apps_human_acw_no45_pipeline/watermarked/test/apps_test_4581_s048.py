ss = input()
ans = sum(100 for i in range(len(ss)) if ss[i] == 'o') + 700
print(ans)
