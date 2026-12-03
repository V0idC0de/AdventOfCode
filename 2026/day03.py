import time
from itertools import pairwise
from collections import Counter
import operator
from functools import reduce
import math
from itertools import combinations

with open(f'{__file__.split(".")[0]}.txt') as f:
    input_lines = [l.strip() for l in f.readlines()]


def find_tree_idxs(tree_row: int) -> list[int]:
    """ Finds all indices (bit-shifts) where a 1 is present in tree_row. Zero-based, counted from low-bits first, sorted ascending. """
    if tree_row == 0:
        return []
    int_binary_length = math.ceil(math.log2(tree_row))
    return [
        i
        for i in range(int_binary_length + 1)
        if (tree_row >> i) & 1 == 1
    ]



if __name__ == "__main__":
    start_time = time.perf_counter_ns()

    # Each element is the bit-mask for a row
    input_as_binary = [
        [(1 if c == "#" else 0) for c in line]
        for line in input_lines if line
    ]
    # Make each line be a binary number, where 1 indicates the trees and 0 is empty space.
    # Bit-shift by i positions, starting at the length of the line (bin_list), so first character ends up at the very right.
    bitmap = [
        reduce(
            operator.or_,
            (n << (len(bin_list) - i - 1) for i, n in enumerate(bin_list))
        )
        for bin_list in input_as_binary
    ]
    bitmap_len = len(bitmap)
    tree_idxs = [find_tree_idxs(tree_row) for tree_row in bitmap]
    
    # Part 1
    squares = 0
    for i, tree_map in enumerate(bitmap):
        for tl_idx, tr_idx in combinations(tree_idxs[i], 2):
            distance = abs(tr_idx - tl_idx)
            if i + distance >= bitmap_len:
                continue
            mask = (1 << tl_idx) | (1 << tr_idx)
            if (tree_map & mask) ^ (bitmap[i + distance] & mask) == 0:
                squares += 1
    print(f"Squares found: {squares}")
        
    # Part 2
    squares = 0
    # Iterate each row of trees
    for i, tree_map in enumerate(bitmap):
        # Iterate each tree index found in that row, treating it as top-left corner
        for tl_idx in tree_idxs[i]:
            # Iterate each row after it
            for r_dist in range(bitmap_len - i):
                # Iterate each index of that row, considering them as top-right corner
                for tr_idx in tree_idxs[i + r_dist]:
                    # If the tree is not to the right of the top-left corner, discard it
                    if tl_idx <= tr_idx:
                        continue
                    # Determine horizontal distance between the two trees
                    l_dist = tl_idx - tr_idx
                    # If the combined r_dist and l_dist pushes the bottom-right corner out-of-bounds, discard it
                    if i + r_dist + l_dist >= bitmap_len:
                        continue
                    
                    # Combine the top corners into one binary number, then the bottom corners
                    top_row = ((1 << tl_idx) | (1 << tr_idx))
                    bl_row = bitmap[i + l_dist] & (1 << (tl_idx + r_dist))
                    br_row = bitmap[i + l_dist + r_dist] & (1 << (tr_idx + r_dist))
                    bottom_row = ((bl_row | br_row) >> r_dist)
                    if top_row ^ bottom_row == 0:
                        squares += 1
    print(f"All squares with skewed: {squares}")
                    

    end_time = time.perf_counter_ns()
    print(f"Execution time: {(end_time - start_time) / 1_000_000} ms")
