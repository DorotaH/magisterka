n, x_list = int(input()), list(map(int, input().split()))
ave = sum(x_list, 0) / n
p = int(ave) + (1 if ave - int(ave) > 1 / 2 else 0)
ans = sum([(p - x_i) ** 2 for x_i in x_list], 0)
print(ans)
