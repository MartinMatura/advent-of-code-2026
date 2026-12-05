barcodes = []
with open("day4input.txt", 'r') as f:
    for l in f.readlines():
        barcodes.append(l.strip())

def find_min_n_instructions(barcode):
    for i in range(1, len(barcode)+1): # check all possible lengths of repeated subsequence within the barcode, starting at 1
            checked_indices = set() # track indices in current barcode that have already been checked for the current subsequence length i
            for j, ch in enumerate(barcode): # for each character in the current barcode...
                if ch == '?' or j in checked_indices: # skip if it is a ? or it was already checked
                    checked_indices.add(j) # add to checked_indices in case ch is a ?
                    continue
                valid = True
                for k in barcode[j%i::i]: # check if it would be possible to fit a subsequence of length i with ch at position j inside the current barcode
                    if k != ch and k != '?': # if ch would fall onto an index k where a different char than ch or ? already is, a subsequence of length i is not possible and we can continue to next i
                        valid = False
                        break
                if valid: # if it would be possible, add the indices inside the barcode that were just checked to checked_indices and continue to the next char
                    checked_indices |= set(range(j%i, len(barcode), i))
                else: # otherwise move on to the next value of i because a subsequence of this length cannot be possible
                    break
            if len(checked_indices) == len(barcode): # if all indices were successfully checked and added to checked_indices then a sequence of i instructions can be used to generate the barcode
                return i

print("Task 1:", sum(list(map(find_min_n_instructions, barcodes))))
print("Task 2:", find_min_n_instructions("".join(barcodes)))
