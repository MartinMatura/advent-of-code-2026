info_dict = {}
points = set()

from z3 import *

# parse input into dict of lists of information for each point (some points have more than 1 entry in the input) and a set of all points appearing in input
with open('day7input.txt', 'r') as f:
    for l in f.readlines():
        words = l.strip().split()
        curr_point = words[0]
        points.add(curr_point)
        if words[2] == "between":
            p1 = words[3]
            p2 = words[5]
            if curr_point in info_dict.keys():
                info_dict[curr_point].append(("between", (p1, p2)))
            else:
                info_dict[curr_point] = [("between", (p1, p2))]
            points.add(p1)
            points.add(p2)
        elif words[2] == "at":
            if curr_point in info_dict.keys():
                info_dict[curr_point].append(("at", tuple(map(int, words[3].split(',')))))
            else:
                info_dict[curr_point] = [("at", tuple(map(int, words[3].split(','))))]
        else:
            p = words[4]
            if curr_point in info_dict.keys():
                info_dict[curr_point].append(("offset", (tuple(map(int, words[2].split(','))), p)))
            else:
                info_dict[curr_point] = [("offset", (tuple(map(int, words[2].split(','))), p))]
            points.add(p)

# define z3-solver variables for x and y coordinate of each point appearing in input
point_map = {point: {'x': Real(f"{point}_x"), 'y': Real(f"{point}_y")} for point in points}
s = Solver()

# parse all information into z3-solver constraints
for info_item in info_dict.items():
    point, info_data_list = info_item
    point_x = point_map[point]['x']
    point_y = point_map[point]['y']
    for info_entry in info_data_list:
        info_type = info_entry[0]
        info_data = info_entry[1]
        if info_type == "at":
            x = info_data[0]
            y = info_data[1]
            s.add(point_x == x, point_y == y)
        elif info_type == "between":
            p1 = info_data[0]
            p2 = info_data[1]
            p1_x = point_map[p1]['x']
            p1_y = point_map[p1]['y']
            p2_x = point_map[p2]['x']
            p2_y = point_map[p2]['y']
            s.add(point_x == (p1_x + p2_x)/2, point_y == (p1_y + p2_y)/2)
        else:
            dx = info_data[0][0]
            dy = info_data[0][1]
            p = info_data[1]
            p_x = point_map[p]['x']
            p_y = point_map[p]['y']
            s.add(point_x == p_x + dx, point_y == p_y + dy)

# solve for constraints added to the solver and print resulting coordinates of X
s.check()
m = s.model()
print(f"Task 2: ({m[point_map['X']['x']]}, {m[point_map['X']['y']]})")

