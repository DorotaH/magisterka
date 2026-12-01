I = [int(i) for i in input().split()]
conf, friend = I[0], I[1]
mod = conf % friend
answer = [int((conf - mod) / friend) for _ in range(friend)]
for i in range(mod):
    answer[i] += 1
ans = "".join(str(answer[i]) + " " for i in range(friend))
print(ans[:-1])
