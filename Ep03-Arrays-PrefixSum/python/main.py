# DSA: Zero to Interview - Ep 3: Arrays + Prefix Sum
# The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
#
# Run:  python main.py   (Python 3.8+)

import random
import sys
import time


class NumArray:
    """Range Sum Query - Immutable (LeetCode 303). O(n) build, O(1) per query."""

    def __init__(self, nums):
        self.prefix = [0] * (len(nums) + 1)          # n + 1 slots, prefix[0] = 0
        for i, v in enumerate(nums):
            self.prefix[i + 1] = self.prefix[i] + v

    def sum_range(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]


def insert_at(a, count, index, value):
    """Insert into a fixed-size list with free space at the end. O(n): shift right."""
    for i in range(count, index, -1):
        a[i] = a[i - 1]
    a[index] = value
    return count + 1


def delete_at(a, count, index):
    """Delete at index. O(n): shift left."""
    for i in range(index, count - 1):
        a[i] = a[i + 1]
    return count - 1


def index_of(a, count, target):
    """Search an unsorted array. O(n)."""
    for i in range(count):
        if a[i] == target:
            return i
    return -1


def running_sum(nums):
    """Running Sum of 1d Array (LeetCode 1480). O(n) time, O(1) extra space."""
    for i in range(1, len(nums)):
        nums[i] += nums[i - 1]
    return nums


def check(name, ok):
    print(("PASS" if ok else "FAIL") + "  " + name)


def main():
    print("== 1. Array basics ==")
    nums = [0] * 5
    print(nums)                 # [0, 0, 0, 0, 0]
    nums[2] = 42
    print(nums[2], len(nums))   # 42 5   (O(1))
    try:
        print(nums[5])
    except IndexError as e:
        print("nums[5] ->", type(e).__name__ + ":", e)

    print("\n== 2. Insert / delete / search (O(n)) ==")
    a = [3, 8, 1, 9, 0, 0]
    count = insert_at(a, 4, 1, 7)
    print(a[:count])
    check("insert_at(1, 7)", a[:count] == [3, 7, 8, 1, 9])
    count = delete_at(a, count, 1)
    check("delete_at(1)", a[:count] == [3, 8, 1, 9])
    check("index_of(5) = -1", index_of(a, count, 5) == -1)

    print("\n== 3. How a Python list grows (over-allocates ~12.5% each time; List<T> doubles) ==")
    lst, last = [], -1
    for i in range(1, 34):
        lst.append(i)
        size = sys.getsizeof(lst)
        if size != last:
            print(f"len {len(lst):2}   bytes {size}")
            last = size

    print("\n== 4. Prefix sum (LeetCode 303) + Running Sum (LeetCode 1480) ==")
    na = NumArray([3, 1, 4, 1, 5])
    print(na.sum_range(1, 3))   # 6
    check("sum_range(1, 3) = 6", na.sum_range(1, 3) == 6)
    check("sum_range(0, 4) = 14", na.sum_range(0, 4) == 14)
    check("running_sum([1,2,3,4]) = [1,3,6,10]", running_sum([1, 2, 3, 4]) == [1, 3, 6, 10])

    # Python's plain loop is slow, so this demo uses fewer numbers than C# and Java.
    n, q = 20_000, 2_000
    print(f"\n== 5. Timing demo: {n:,} numbers, {q:,} range questions ==")
    rnd = random.Random(42)
    big = [rnd.randint(1, 999) for _ in range(n)]
    L = [0] * q
    R = [0] * q
    for k in range(q):
        L[k] = rnd.randrange(n)
        R[k] = rnd.randrange(L[k], n)

    t = time.perf_counter()
    s1 = 0
    for k in range(q):
        for i in range(L[k], R[k] + 1):
            s1 += big[i]
    print(f"Loop:   {(time.perf_counter() - t) * 1000:7.1f} ms   total {s1}")

    t = time.perf_counter()
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + big[i]
    s2 = sum(prefix[R[k] + 1] - prefix[L[k]] for k in range(q))
    print(f"Prefix: {(time.perf_counter() - t) * 1000:7.1f} ms   total {s2}")
    check("same total", s1 == s2)
    print("(Times depend on your machine.)")


if __name__ == "__main__":
    main()
