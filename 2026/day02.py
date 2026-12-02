import time
from itertools import pairwise
from collections import Counter


with open(f'{__file__.split(".")[0]}.txt') as f:
    input_lines = [l.strip() for l in f.readlines()]


def calc_distance(idx: int, next_idx: int, cycle_length: int) -> int:
    # Subtract 1 to push into negative for identical idx and next_idx -> one round trip instead of no move.
    # Basically a "shift by one" in the distance list.
    # Then add one to negate the subtraction and get the correct distance.
    # This is a no-if alternative to an explicit check for distance == 0 and setting it to cycle_length.
    distance = (next_idx - idx - 1) % cycle_length + 1
    return distance


def program_distance(program: str | list[str], waypoints: str, start_point: str) -> int:
    program = "".join(program)
    program_idxs = [waypoints.find(c) for c in program]
    steps = list(pairwise([waypoints.find(start_point), *program_idxs]))
    print(f"Steps planned: {steps}")
    distance_traveled = [
        calc_distance(idx, next_idx, len(waypoints))
        for idx, next_idx in pairwise([indices[0], *program_idxs])
    ]
    return sum(distance_traveled)


if __name__ == "__main__":
    start_time = time.perf_counter_ns()
    waypoints = "roygbv"
    indices = list(range(len(waypoints)))
    print(waypoints)
    print(indices)

    # Part 1
    p1_distance = program_distance(input_lines[0], waypoints=waypoints, start_point=waypoints[0])
    print(f"Part 1 distance traveled: {p1_distance})")

    # Part 2
    waypoints_count = dict(Counter(input_lines[0]))
    arranged_program = [
        c * waypoints_count.get(c, 0)
        for c in [waypoints[0], *reversed(waypoints[1:])]
    ]
    
    print(f"Waypoints count: {waypoints_count}")
    print(f"Waypoints arranged: {arranged_program}")
    
    p2_distance = program_distance(arranged_program, waypoints=waypoints, start_point=waypoints[0])
    print(f"Part 2 distance traveled: {p2_distance}")

    end_time = time.perf_counter_ns()
    print(f"Execution time: {(end_time - start_time) / 1_000_000} ms")
