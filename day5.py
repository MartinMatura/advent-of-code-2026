from day5input import function_list

three_btn_vals = set([f1(f2(f3(0))) for f1 in function_list for f2 in function_list for f3 in function_list])

print("Task 1:", sum(three_btn_vals))

seen_btn_vals = set()
val_queue = [0]

while len(val_queue) > 0:
    curr_val = val_queue.pop()
    new_vals = [f(curr_val) for f in function_list]
    for new_val in new_vals:
        if new_val < 10000 and new_val not in seen_btn_vals:
            seen_btn_vals.add(new_val)
            val_queue.append(new_val)

print("Task 2:", sum(seen_btn_vals))
