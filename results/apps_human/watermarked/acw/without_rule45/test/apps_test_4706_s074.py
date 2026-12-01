c_lst = [str(input()) for _ in range(3)]
ans = ''.join(c_lst[i][i] for i in range(3))
print(ans)
