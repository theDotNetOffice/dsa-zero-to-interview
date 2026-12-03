# DSA: Zero to Interview - Ep 6: Recursion, from basics to problem solving
# The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
#
# Run:  python main.py   (Python 3.8+)
#
# Recipe: 1) base case  2) trust the smaller call  3) build the answer for n.
# Note: Python's default recursion limit is about 1000 calls (sys.getrecursionlimit()).

import time


def countdown(n):
    if n == 0:                  # base case
        return
    print(n)
    countdown(n - 1)            # recursive case: smaller n


def factorial(n):
    if n <= 1:                  # base case: 0! = 1! = 1
        return 1
    return n * factorial(n - 1)


def sum_to(n):
    if n == 0:                  # base case
        return 0
    return n + sum_to(n - 1)


def fib(n):
    if n == 0:                  # base case 1
        return 0
    if n == 1:                  # base case 2
        return 1
    return fib(n - 1) + fib(n - 2)    # two calls! (slow, see Ep 7)


def reverse(s):
    if len(s) <= 1:             # base case: "" or one character
        return s
    return reverse(s[1:]) + s[0]


def power(x, n):                # quiz: power(2, 3) = 8
    if n == 0:
        return 1
    return x * power(x, n - 1)


def factorial_loop(n):          # recursion vs iteration: O(n) time, O(1) space
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def sum_to_forgot_return(n):    # common mistake: runs, but the answer is wrong
    if n == 0:
        return 0
    sum_to_forgot_return(n - 1)  # result thrown away
    return n


def check(name, got, want):
    print(f"{'PASS' if got == want else 'FAIL'}  {name} = {got!r}")


def main():
    countdown(5)
    check("factorial(5)", factorial(5), 120)
    check("factorial(13)", factorial(13), 6_227_020_800)
    check("sum_to(5)", sum_to(5), 15)
    check("fib(6)", fib(6), 8)
    check("reverse('hello')", reverse("hello"), "olleh")
    check("power(2, 3)", power(2, 3), 8)
    check("factorial_loop(5)", factorial_loop(5), 120)
    check("sum_to_forgot_return(5) (bug: not 15)", sum_to_forgot_return(5), 5)

    # Python is much slower per call than C#/Java, so we time fib(30) instead of fib(40).
    t0 = time.perf_counter()
    f30 = fib(30)
    print(f"fib(30) = {f30}   {(time.perf_counter() - t0) * 1000:.0f} ms   (each call makes two more calls)")

    # Missing base case → RecursionError in Python (StackOverflowException in C#):
    try:
        def no_base(n):
            return no_base(n - 1)
        no_base(5)
    except RecursionError as e:
        print("no base case →", type(e).__name__)


if __name__ == "__main__":
    main()
