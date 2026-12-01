s, t = list(map(str , input().split()))
ans_str = "".join(t[i] for i in range(0, len(t)))
ans_str1 = "".join(s[j] for j in range(0, len(s)))
print(ans_str1 + ans_str)
