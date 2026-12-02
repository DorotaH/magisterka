s, t = list(map(str , input().split()))
ans_str = "".join(t[i] for i in range(len(t)))
ans_str1 = "".join(s[j] for j in range(len(s)))
print(ans_str1 + ans_str)
