n = int(input())
seat = [0] * (1 + 10 ** 5)
for _ in range(n):
    l, r = list(map(int, input().split()))
    seat[l - 1] += 1
    seat[r] -= 1

for i in range(1, 10 ** 5):
    seat[i] += seat[i - 1]

res = sum(bool(seat[i] == 1)
      for i in range(10 ** 5))
print(res)
