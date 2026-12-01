a, b, c, d = map(int, input().split())
ans_list = [c * a, d * a, c * b, d * b]
ans_list.sort()
ans = ans_list.pop()
print(ans)
