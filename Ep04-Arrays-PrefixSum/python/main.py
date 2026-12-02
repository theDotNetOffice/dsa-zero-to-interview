"""
DSA: Zero to Interview - Ep 4: Arrays - Prefix Sum
The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice

Run:  python main.py
"""
import random
import time


# 1) Running Sum of 1d Array (LeetCode 1480)
#    Time O(n), extra space O(1): we update the array in place.
def running_sum(nums):
    for i in range(1, len(nums)):
        nums[i] += nums[i - 1]
    return nums


# 2) Range Sum Query - Immutable (LeetCode 303)
#    Build prefix sums once in O(n), then answer every query in O(1).
#    prefix[i] = sum of the first i numbers, so prefix[0] = 0.
class NumArray:
    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            self.prefix[i + 1] = self.prefix[i] + x

    def sum_range(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]


# 3) Move Zeroes (LeetCode 283)
#    Two pointers, in place. Time O(n), extra space O(1).
def move_zeroes(nums):
    write = 0  # next position for a non-zero number
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums


# 4) Big-O demo: same answers, very different speed.
#    Naive: add up the range every time -> O(n) per query.
#    Prefix sums: one subtraction        -> O(1) per query.
def naive_sum_range(nums, left, right):
    total = 0
    for i in range(left, right + 1):
        total += nums[i]
    return total


def big_o_demo(n=20_000, q=2_000):
    rng = random.Random(42)
    nums = [rng.randint(-100, 100) for _ in range(n)]
    queries = []
    for _ in range(q):
        a, b = rng.randrange(n), rng.randrange(n)
        queries.append((min(a, b), max(a, b)))

    start = time.perf_counter()
    naive = [naive_sum_range(nums, l, r) for l, r in queries]
    naive_time = time.perf_counter() - start

    start = time.perf_counter()
    na = NumArray(nums)
    fast = [na.sum_range(l, r) for l, r in queries]
    fast_time = time.perf_counter() - start

    assert naive == fast, "both methods must give the same answers"
    print(f"\nBig-O demo: {n:,} numbers, {q:,} range queries")
    print(f"  Naive  O(n) per query : {naive_time * 1000:8.1f} ms")
    print(f"  Prefix O(1) per query : {fast_time * 1000:8.1f} ms")
    print(f"  Same answers, about {naive_time / max(fast_time, 1e-9):,.0f}x faster")


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"[{status}] {name}: {got}" + ("" if got == expected else f" (expected {expected})"))


if __name__ == "__main__":
    print("DSA Ep 4: Arrays - Prefix Sum\n")
    check("Running sum", running_sum([1, 2, 3, 4]), [1, 3, 6, 10])
    na = NumArray([-2, 0, 3, -5, 2, -1])
    check("Range sum (0, 2)", na.sum_range(0, 2), 1)
    check("Range sum (2, 5)", na.sum_range(2, 5), -1)
    check("Range sum (0, 5)", na.sum_range(0, 5), -3)
    check("Move zeroes", move_zeroes([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0])
    big_o_demo()
