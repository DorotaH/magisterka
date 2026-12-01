a, b, c, d = map(int, input().split())

Ans1, Ans2 = a * c, a * d
Ans3, Ans4 = b * c, b * d

nums = [Ans1, Ans2, Ans3, Ans4]
print(max(nums))
