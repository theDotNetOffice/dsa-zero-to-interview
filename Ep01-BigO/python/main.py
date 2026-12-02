"""
DSA: Zero to Interview - Ep 1: What is DSA + Big-O time complexity
The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice

Run:  python main.py
"""
import random
import time

steps = 0


# O(1): one step, whatever the size of the list
def get_first(nums):
    global steps
    steps += 1
    return nums[0]


# O(n): one pass over the list
def find_max(nums):
    global steps
    best = nums[0]
    for x in nums:
        steps += 1
        if x > best:
            best = x
    return best


# O(n^2): a loop inside a loop compares every pair
def has_duplicate_slow(nums):
    global steps
    n = len(nums)
    for i in range(n):
        for j in range(n):
            steps += 1
            if i != j and nums[i] == nums[j]:
                return True
    return False


# O(log n): binary search halves the range every guess
def guess_number(secret, low, high):
    guesses = 0
    while low <= high:
        mid = low + (high - low) // 2
        guesses += 1
        if mid == secret:
            return guesses
        if mid < secret:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# O(n): one loop, and each set check is O(1) on average
def has_duplicate_fast(nums):
    global steps
    seen = set()
    for x in nums:
        steps += 1
        if x in seen:
            return True
        seen.add(x)
    return False


if __name__ == "__main__":
    small = [7, 3, 9, 4, 6]

    steps = 0
    print(f"get_first  = {get_first(small)}   steps = {steps}   -> O(1)")
    steps = 0
    print(f"find_max   = {find_max(small)}   steps = {steps}   -> O(n)")
    steps = 0
    print(f"duplicate  = {has_duplicate_slow([7, 3, 9, 4])}   steps = {steps}  -> O(n^2)")
    print(f"guess 63 in 1..100 took {guess_number(63, 1, 100)} guesses   -> O(log n)")

    # Python loops are slower than C#/Java, so we use fewer numbers here.
    n = 5_000
    big = list(range(n))
    random.Random(42).shuffle(big)
    print(f"\nTiming with {n:,} numbers (no duplicates, so the worst case):")

    steps = 0
    t = time.perf_counter()
    fast = has_duplicate_fast(big)
    fast_ms = (time.perf_counter() - t) * 1000
    print(f"  set        O(n)   : {fast!s:<5} {steps:>15,} steps {fast_ms:10.1f} ms")

    steps = 0
    t = time.perf_counter()
    slow = has_duplicate_slow(big)
    slow_ms = (time.perf_counter() - t) * 1000
    print(f"  nested     O(n^2) : {slow!s:<5} {steps:>15,} steps {slow_ms:10.1f} ms")
    print(f"  Same answer, about {slow_ms / max(fast_ms, 0.001):,.0f}x slower")
