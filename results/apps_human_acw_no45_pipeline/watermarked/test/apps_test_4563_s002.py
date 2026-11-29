n = int(input())
vote_t = 1
vote_a = 1
    
for _ in range(n):
    t, a = list(map(int, input().split()))
    n = max((t + vote_t - 1) // t, (a + vote_a - 1) // a)
    vote_t = t * n
    vote_a = a * n

print(vote_t + vote_a)
