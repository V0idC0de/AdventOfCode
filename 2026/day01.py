import time
from operator import mul
from functools import reduce
from collections import Counter

with open(f'{__file__.split(".")[0]}.txt') as f:
    input_lines = [l.strip() for l in f.readlines()]


def sorted_ids_by_frequency_desc(item_list: list[int]) -> tuple[int, ...]:
    counter = Counter(sorted(item_list))
    return tuple(k for k, _ in sorted(counter.items(), key=lambda x: x[1], reverse=True))


if __name__ == "__main__":
    start_time = time.perf_counter_ns()

    # Part 1
    frequency = sorted_ids_by_frequency_desc([int(line) for line in input_lines])
    print(f"Most frequent IDs: {frequency[:3]}")
    product = reduce(mul, frequency[:3])
    print(f"Product of 3 most frequent IDs: {product}")

    # Part 2
    print(f"Least frequent IDs: {frequency[-3:]}")
    product = reduce(mul, frequency[-3:])
    print(f"Product of 3 least frequent IDs: {product}")
    

    end_time = time.perf_counter_ns()
    print(f"Execution time: {(end_time - start_time) / 1_000_000} ms")
