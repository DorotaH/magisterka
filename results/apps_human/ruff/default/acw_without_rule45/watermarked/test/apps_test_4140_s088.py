s = input()
cnt = sum(
    bool(i % 2 == 0 and s[i] == "0" or i % 2 != 0 and s[i] == "1")
    for i in range(len(s))
)
print(min(cnt, len(s) - cnt))
