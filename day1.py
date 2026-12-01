nums = {}
with open("day1input.txt", 'r') as f:
    for l in f.readlines():
        n = int(l.strip())
        if n in nums.keys():
            nums[n] += 1
        else:
            nums[n] = 1

sorted_nums = list(map(lambda x: x[0], sorted(nums.items(), key=lambda x: x[1], reverse=True)))

print("Task 1:", sorted_nums[0] * sorted_nums[1] * sorted_nums[2])
print("Task 2:", sorted_nums[-1] * sorted_nums[-2] * sorted_nums[-3])