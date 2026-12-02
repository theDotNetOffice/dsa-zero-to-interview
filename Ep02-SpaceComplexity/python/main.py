# DSA: Zero to Interview · Ep 2 · Space complexity + best, average, worst case
# The DotNet Office · https://www.youtube.com/@TheDotNetOffice
import sys
import tracemalloc


def sum_iter(nums):
    """O(n) time, O(1) extra space."""
    total = 0
    for i in range(len(nums)):
        total += nums[i]
    return total


def reverse_copy(nums):
    """O(n) time, O(n) extra space: a new list of n items."""
    n = len(nums)
    result = [0] * n
    for i in range(n):
        result[i] = nums[n - 1 - i]
    return result


def reverse_in_place(nums):
    """O(n) time, O(1) extra space: two pointers and a swap."""
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


def sum_rec(nums, n):
    """O(n) time, O(n) extra space: n frames on the call stack."""
    if n == 0:
        return 0
    return nums[n - 1] + sum_rec(nums, n - 1)


def linear_search(nums, target):
    """Best O(1), worst O(n), average ~n/2 → O(n). Returns (index, steps)."""
    steps = 0
    for i in range(len(nums)):
        steps += 1
        if nums[i] == target:
            return i, steps
    return -1, steps


def extra_mb(fn, *args):
    tracemalloc.start()
    fn(*args)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1_000_000


if __name__ == "__main__":
    nums = [4, 8, 15, 16, 23, 42]
    print("sum_iter         =", sum_iter(nums))
    print("sum_rec          =", sum_rec(nums, len(nums)))
    print("reverse_copy     =", reverse_copy(nums))
    reverse_in_place(nums)
    print("reverse_in_place =", nums)

    big = list(range(1_000_000))
    print()
    print(f"reverse_copy     extra memory: {extra_mb(reverse_copy, big):6.1f} MB   O(n) space")
    print(f"reverse_in_place extra memory: {extra_mb(reverse_in_place, big):6.1f} MB   O(1) space")

    print()
    data = list(range(1, 1001))
    for target in (1, 500, 5000):
        _, steps = linear_search(data, target)
        print(f"target {target:4}: {steps:4} steps")

    # Python stops deep recursion with RecursionError (default limit about 1,000 frames).
    print()
    try:
        sum_rec([0] * 100_000, 100_000)
    except RecursionError as e:
        print("sum_rec on 100,000 numbers ->", type(e).__name__, "(the call stack is O(n) space)")
