# DSA: Zero to Interview - Ep 4: Two Pointers
#   Part 1: the Two Pointers technique   |   Part 2: Container With Most Water (LeetCode 11)
# The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
#
# Run:  python main.py   (Python 3.8+)

import random
import time


# ---------------- Part 1 · Pattern 1: from both ends ----------------
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


def two_sum(nums, target):
    """Two Sum II (LeetCode 167), sorted input, 0-based indexes. O(n) time, O(1) space."""
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        if s < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]


# ---------------- Part 1 · Pattern 2: same direction ----------------
def remove_duplicates(nums):
    """LeetCode 26: returns the number of unique values, in place."""
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


def move_zeroes(nums):
    """LeetCode 283: zeros to the end, order of the rest kept."""
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1


# ---------------- Part 1 · Pattern 3: one pointer in each array ----------------
def merge_sorted(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]


# ---------------- Part 2 · Container With Most Water ----------------
def max_area_brute(height):
    """O(n²): try every pair."""
    best = 0
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            best = max(best, min(height[i], height[j]) * (j - i))
    return best


def max_area(height):
    """O(n): start widest, always move the shorter line."""
    left, right, best = 0, len(height) - 1, 0
    while left < right:
        area = min(height[left], height[right]) * (right - left)
        best = max(best, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


def check(name, ok):
    print(("PASS" if ok else "FAIL") + "  " + name)


def main():
    print("== Part 1: Two Pointers ==")
    check('is_palindrome("racecar") = True', is_palindrome("racecar"))
    check('is_palindrome("hello") = False', not is_palindrome("hello"))
    check("two_sum([2,3,5,7,11,15], 16) = [2, 4]", two_sum([2, 3, 5, 7, 11, 15], 16) == [2, 4])
    d = [1, 1, 2, 2, 2, 3, 4, 4]
    k = remove_duplicates(d)
    check("remove_duplicates = 4 (1, 2, 3, 4)", k == 4 and d[:k] == [1, 2, 3, 4])
    z = [0, 1, 0, 3, 12]
    move_zeroes(z)
    check("move_zeroes = [1, 3, 12, 0, 0]", z == [1, 3, 12, 0, 0])
    check("merge_sorted([1,4,7], [2,3,9])", merge_sorted([1, 4, 7], [2, 3, 9]) == [1, 2, 3, 4, 7, 9])

    print("\n== Part 2: Container With Most Water ==")
    h = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    check("max_area_brute(example) = 49", max_area_brute(h) == 49)
    check("max_area(example) = 49", max_area(h) == 49)
    check("max_area([4,3,2,1,4]) = 16", max_area([4, 3, 2, 1, 4]) == 16)

    # Python's plain loops are slow, so this demo uses 3,000 heights (C# and Java use 100,000).
    n = 3_000
    print(f"\nTiming demo: {n:,} random heights")
    rnd = random.Random(42)
    big = [rnd.randint(1, 10000) for _ in range(n)]
    t = time.perf_counter(); b1 = max_area_brute(big)
    print(f"Brute force:  {(time.perf_counter() - t) * 1000:9.2f} ms   best {b1}")
    t = time.perf_counter(); b2 = max_area(big)
    print(f"Two pointers: {(time.perf_counter() - t) * 1000:9.2f} ms   best {b2}")
    check("same answer", b1 == b2)
    print("(Times depend on your machine.)")


if __name__ == "__main__":
    main()
