user_input = int(input())
count = 0
for i in range(user_input + 1):
    if 0 != i % 2:
        count = count + 1
final_result = count / user_input
print("%.10f" % final_result)
