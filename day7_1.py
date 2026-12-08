info_dict = {}

# parse input into dictionary of information for each point in input
with open('day7input.txt', 'r') as f:
    for l in f.readlines():
        words = l.strip().split()
        curr_point = words[0]
        if words[2] == "between":
            info_dict[curr_point] = ("between", (words[3], words[5]))
        elif words[2] == "at":
            info_dict[curr_point] = ("at", tuple(map(int, words[3].split(','))))
        else:
            info_dict[curr_point] = ("offset", (tuple(map(int, words[2].split(','))), words[4]))

# recursively find coordinates of a given point
def get_loc_rec(point):
    info_type, info = info_dict[point]
    if info_type == "at":
        return info
    elif info_type == "between":
        p1 = get_loc_rec(info[0])
        p2 = get_loc_rec(info[1])
        return ((p1[0]+p2[0])//2, (p1[1]+p2[1])//2)
    else:
        offset = info[0]
        p1 = get_loc_rec(info[1])
        return (p1[0] + offset[0], p1[1] + offset[1])

print("Task 1:", get_loc_rec("SHOVEL"))