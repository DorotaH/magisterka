x = int(input())
ans_s, ans_a = x // 11, x % 11
if 1 <= ans_a <= 6:
    print(2 * ans_s + 1)
elif 0 == ans_a:
    print(2 * ans_s)
else:
    print(2 + 2 * ans_s)
