s = input()

s = s[::-1]

counts = [0] * 2019
counts[0] = 1

num = 0
d = 1


for char in s:
    num += int(char) * d
    num %= 2019
    d *= 10
    d %= 2019
    counts[num] += 1

ans = sum((cnt - 1) * cnt // 2 for cnt in counts)
print(ans) # 答えの出力   

