# Ep 6: Recursion – From Basics to Problem Solving

Video on [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice): what recursion is, base case and recursive case, how to spot recursive problems, a 3-step recipe, classic examples, recursion vs iteration and common mistakes (live stack overflow).

## The recipe

1. **Base case:** the smallest input and its answer (stops the recursion).
2. **Trust:** assume the function already works for a smaller input.
3. **Build:** use that smaller answer to answer for `n`.

## Examples in the code

| Function | Base case | Recursive case | Result |
|----------|-----------|----------------|--------|
| `Countdown(n)` | `n == 0` → stop | print `n`, `Countdown(n - 1)` | 5 4 3 2 1 |
| `Factorial(n)` | `n <= 1` → 1 | `n * Factorial(n - 1)` | 5! = 120 (use `long`: 13! = 6,227,020,800) |
| `SumTo(n)` | `n == 0` → 0 | `n + SumTo(n - 1)` | 15 = n(n+1)/2 |
| `Fib(n)` | `fib(0) = 0`, `fib(1) = 1` | `Fib(n-1) + Fib(n-2)` | fib(6) = 8 (two calls each → slow, see Ep 7) |
| `Reverse(s)` | length ≤ 1 → `s` | `Reverse(s[1..]) + s[0]` | "olleh" |

## Recursion vs iteration

Same answer and same O(n) time for factorial, but the loop uses **O(1)** space while recursion keeps every waiting call on the stack (**O(n)**). Choose recursion for naturally recursive problems (trees, folders, divide and conquer, trying all possibilities); a simple straight line is usually simpler and safer as a loop.

## Common mistakes

1. Missing base case → calls never stop → `StackOverflowException` (cannot be caught in .NET).
2. The input doesn't get smaller (`Countdown(n)` instead of `n - 1`) → same crash.
3. The base case doesn't cover every input (`Fib` with only `n == 1` → `Fib(0)` → `Fib(-1)` …).
4. Forgetting to return the result of the recursive call.

## Run it

**C#**: `cd csharp && dotnet run -c Release` · **Python**: `cd python && python main.py` · **Java**: `cd java && javac Main.java && java Main`

## Practice next

- [Fibonacci Number (509)](https://leetcode.com/problems/fibonacci-number/)
- [Reverse String (344)](https://leetcode.com/problems/reverse-string/) — now recursively
- [Pow(x, n) (50)](https://leetcode.com/problems/powx-n/)

**Next episode:** Ep 7 — Recursion internals: call stack and recursion tree.
