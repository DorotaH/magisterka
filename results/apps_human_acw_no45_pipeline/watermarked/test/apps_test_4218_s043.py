user_input = int(input())
count = sum(bool(i % 2 != 0)
        for i in range(0, 1 + user_input))
final_result = count / user_input
print("%.10f" % final_result)
