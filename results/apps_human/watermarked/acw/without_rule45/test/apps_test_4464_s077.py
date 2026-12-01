a, b, c = map(int, input().split())
res = sum(bool((i * a) % b == c)
      for i in range(1, 101))
print("YES") if res > 0 else print("NO")
