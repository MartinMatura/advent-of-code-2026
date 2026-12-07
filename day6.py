nodes = {}

# build undirected graph from input
with open("day6input.txt", 'r') as f:
    for l in f.readlines():
        node, neighbours = l.strip().split('-')
        node = int(node)
        neighbours = list(map(int, neighbours.split(',')))
        if node in nodes.keys():
            nodes[node] += neighbours
        else:
            nodes[node] = neighbours
        for neighbour in neighbours:
            if neighbour in nodes.keys():
                nodes[neighbour].append(node)
            else:
                nodes[neighbour] = [node]

# find the corners of the graph and its number of edges
corners = []
n_edges = 0

for key, val in nodes.items():
    if len(val) == 2:
        corners.append(key)
    if len(val) == 3:
        n_edges += 1

# calculate distance from a corner to the centre
dist_to_centre = (n_edges + 4) / 4

# get distances from each corner to each node using BFS
dist_from_corners = {node: [] for node in nodes.keys()}

for corner in corners:
    queue = [(corner, 0)]
    queued = set([corner])
    while len(queue) > 0:
        curr_node, curr_dist = queue.pop(0)
        dist_from_corners[curr_node].append(curr_dist)
        for neighbour in nodes[curr_node]:
            if neighbour not in queued:
                queued.add(neighbour)
                queue.append((neighbour, curr_dist+1))

# node that has same distance from all corners must be the centre
for node, dists in dist_from_corners.items():
    if len(set(dists)) == 1:
        print("Task 1:", node)

# task 2 was solved using pen and paper by finding the coordinates of nodes 1, 2, 3, and 2026 relative to the corners using the known 
# distances to each corner and mapping the resulting coordinats to the coordinates for 1, 2, and 3 given in the problem description

print("Task 2: 33, 51")
