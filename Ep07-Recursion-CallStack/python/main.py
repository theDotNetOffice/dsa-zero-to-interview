# DSA: Zero to Interview - Ep 7: Recursion internals: call stack, stack memory, recursion tree
# The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
#
# Run:  python main.py   (Python 3.8+)

import sys
from functools import lru_cache


# ---------------- linear recursion ----------------
def factorial(n):
    if n <= 1:                   # base case
        return 1
    return n * factorial(n - 1)


def factorial_trace(n, depth=0):
    """Prints the push (winding) and pop (unwinding) phases."""
    pad = "  " * depth
    print(f"{pad}push factorial({n})")
    result = 1 if n <= 1 else n * factorial_trace(n - 1, depth + 1)
    print(f"{pad}pop  factorial({n}) = {result}")
    return result


# ---------------- branching recursion ----------------
calls = 0


def fib(n):
    global calls
    calls += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_calls(n):
    """Number of calls plain recursive fib makes: 2 * fib(n + 1) - 1 (computed without running it)."""
    a, b = 0, 1
    for _ in range(n + 1):
        a, b = b, a + b
    return 2 * a - 1


# ---------------- recursion vs iteration ----------------
def fib_loop(n):                 # O(n) time, O(1) space
    prev, curr = 0, 1
    if n == 0:
        return 0
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


@lru_cache(maxsize=None)         # memoization preview (dynamic programming): O(n)
def fib_memo(n):
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


# ---------------- intro to backtracking ----------------
def subsets(nums, i, cur, output):
    """LeetCode 78: choose → explore → un-choose. 2ⁿ subsets."""
    if i == len(nums):
        output.append(list(cur))
        return
    cur.append(nums[i])          # choose
    subsets(nums, i + 1, cur, output)   # explore
    cur.pop()                    # un-choose
    subsets(nums, i + 1, cur, output)   # explore without it


def check(name, got, want):
    print(f"{'PASS' if got == want else 'FAIL'}  {name} = {got!r}")


def main():
    global calls
    print("== Call stack: factorial(4) ==")
    check("factorial_trace(4)", factorial_trace(4), 24)
    print("Python's recursion limit:", sys.getrecursionlimit(), "(deeper → RecursionError)")

    print("\n== Recursion tree: counting calls ==")
    calls = 0
    fib(5)
    check("calls for fib(5)", calls, 15)
    for n in (20, 25):           # plain Python is slow per call, so we stop at 25 here
        calls = 0
        f = fib(n)
        print(f"fib({n}) = {f:>9,}   calls = {calls:,}")
    print(f"fib(40) would make {fib_calls(40):,} calls")   # 331,160,281

    print("\n== Iteration and memoization ==")
    check("fib_loop(40)", fib_loop(40), 102_334_155)
    check("fib_memo(40)", fib_memo(40), 102_334_155)

    print("\n== Backtracking: all subsets of [1, 2, 3] ==")
    out = []
    subsets([1, 2, 3], 0, [], out)
    for s in out:
        print(s)
    check("number of subsets", len(out), 8)


if __name__ == "__main__":
    main()
