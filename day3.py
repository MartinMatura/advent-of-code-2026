all_tree_locations = []
with open("day3input.txt", 'r') as f:
    for l in f.readlines():
        row_tree_locs = []
        for i, ch in enumerate(l.strip()):
            if ch == '#':
                row_tree_locs.append(i)
        all_tree_locations.append(row_tree_locs)

def count_grid_squares(all_tree_locations):
    square_count = 0
    for i in range(len(all_tree_locations)): # for each row i
        row_tree_locs = all_tree_locations[i]
        for j in range(len(row_tree_locs)-1): # for each tree j in row i
            tree1 = row_tree_locs[j]
            for k in range(j+1, len(row_tree_locs)): # for each tree k that comes after tree j in row i
                tree2 = row_tree_locs[k]
                tree_dist = tree2 - tree1 # get the distance between the trees
                if i+tree_dist < len(all_tree_locations): # check if row (tree_dist + i) exists and has trees in the same location as i and j 
                    grid_square_row_tree_locs = all_tree_locations[i+tree_dist]
                    if tree1 in grid_square_row_tree_locs and tree2 in grid_square_row_tree_locs: # if so, the trees form a grid square
                        square_count += 1
    return square_count

print("Task 1:", count_grid_squares(all_tree_locations))

def count_rotated_squares(all_tree_locations):
    square_count = 0
    seen_squares = set()
    for i in range(1,len(all_tree_locations)): # for each row i
        row_tree_locs = all_tree_locations[i]
        for tree1 in row_tree_locs: # for each tree tree1 in row i
            for j in range(i): # for each row j above i
                for tree2 in all_tree_locations[j]: # for each tree tree2 in row j
                    if tree2 > tree1:
                        x_dist = tree2 - tree1
                        y_dist = i - j
                        tree3_x = tree1 + y_dist
                        tree3_y = i + x_dist
                        tree4_x = tree2 + y_dist
                        tree4_y = j + x_dist
                        if tree3_y < len(all_tree_locations): # check if square wouldn't extend past input boundaries
                            if tree3_x in all_tree_locations[tree3_y] and tree4_x in all_tree_locations[tree4_y]: # check if trees that would complete the square exist
                                square_coords = ((i, tree1), (j, tree2), (tree3_x, tree3_y), (tree4_x, tree4_y))
                                if square_coords not in seen_squares: # check if the square wasn't already counted
                                    square_count += 1
                                    seen_squares.add(square_coords)
    return square_count

print("Task 2:", count_grid_squares(all_tree_locations) + count_rotated_squares(all_tree_locations))                        

