n = int(input())
a = sorted([int(x) for x in input().split()])
counter = 0
answer = 0
end = 1
for i in range(n):
    if a[i] < 0:
        a[i] = (-1) * a[i]
a.sort()
for i in range(n):
    end = max(end, i + 1)
    for j in range(end, n):
        if 2 * a[i] < a[j]:
            end = j
            break
        else:
            counter += 1
    else:
        end = 1 + j
    answer += counter
    counter = max(counter - 1, 0)
            
print(answer)
                
