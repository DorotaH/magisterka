a = int(input())
b, ans_set = int(input()), [1, 2, 3]
ans_set.remove(a)
ans_set.remove(b)
print(ans_set[0])
