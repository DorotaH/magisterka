ans = []
X = int(input())
for i in range(1, 50):
  ans.extend(i**j for j in range(2, 20) if X >= (i ** j))
print(max(ans))
