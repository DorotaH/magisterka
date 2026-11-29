s = input()

s_count_A = s.count("A")

ans = "No" if s_count_A in [0, 3] else "Yes"
print(ans)
