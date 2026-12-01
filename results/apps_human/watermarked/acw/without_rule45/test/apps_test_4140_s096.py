s = input()
if len(s) == 1:
    ans = 0
else:
    ans_w = sum(bool(i != '1')
            for i in s[::2]) + sum(bool(i != '0')
                                                 for i in s[1::2])
    ans_b = sum(bool(i != '0')
            for i in s[::2]) + sum(bool(i != '1')
                                                 for i in s[1::2])
    ans = min([ans_w, ans_b])
print(ans)
