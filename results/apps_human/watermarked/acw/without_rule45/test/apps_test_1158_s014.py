n, c = list(map(int, input().split()))
a = list(map(int, input().split()))
s = set(a)
k = [a.count(i) for i in s]
d = max(k) // c if max(k) % c == 0 else max(k) // c + 1
d *= c
result = sum(d - i for i in k)
print(result)
    
