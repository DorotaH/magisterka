# your code goes here
k, a, b = map(int, input().split())
# //=floor division
floor_a, floor_b = a // k, b // k
ans = floor_b - floor_a
if a % k == 0:
    ans = ans + 1
print(ans)
