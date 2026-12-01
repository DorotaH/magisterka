a, b, c, d = map(int, input().split())
answer = "No"

while a > 0 and 0 < c:
    c -= b
    if 0 >= c:
        answer = "Yes"
    a -= d


print(answer)
