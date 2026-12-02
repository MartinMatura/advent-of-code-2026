dist_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def get_dist(prev, next):
    dist = dist_map[next] - dist_map[prev]
    if dist <= 0:
        return dist + 6
    else:
        return dist

def get_total_dist(program):
    total_dist = 0
    prev = 'r'
    for curr in program:
        dist = get_dist(prev, curr)
        total_dist += dist
        prev = curr
    return total_dist

with open("day2input.txt", 'r') as f:
    program = f.readline().strip()

print("Task 1:", get_total_dist(program))

max_dist = (len(program)-5)*6 + 5*5

print("Task 2:", max_dist)


