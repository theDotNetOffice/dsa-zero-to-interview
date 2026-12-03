# Ep 7: Recursion Internals – Call Stack, Stack Memory & Recursion Tree

Video on [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice): how function calls work, stack frames, push and pop in the Visual Studio **Call Stack** window, stack overflow, recursion trees (linear vs branching), the complexity of recursion, recursion vs iteration and an intro to backtracking.

## Key ideas

- Every call **pushes a stack frame** (parameters, local variables, return address); every return **pops** it. Only the top frame runs; the frames below are paused. Each call has its **own** copy of its variables.
- The main thread's stack is about **1 MB** in .NET on Windows: too many nested calls → `StackOverflowException`.
- **Recursion tree:** each node is one call, its children are the calls it makes.
  - **Number of nodes → time.** **Height → stack space.**
- Rule: **time = number of calls × work per call**, **space = max depth × memory per frame**.

| Function | Recurrence | Time | Space |
|----------|------------|------|-------|
| Factorial (linear) | T(n) = T(n−1) + c | O(n) | O(n) stack |
| Fibonacci (branching) | T(n) = T(n−1) + T(n−2) + c | O(2ⁿ) | O(n) stack |
| Binary search (halving) | T(n) = T(n/2) + c | O(log n) | O(log n) |
| Fibonacci with a loop | – | O(n) | O(1) |

Plain recursive `Fib(n)` makes `2·Fib(n+1) − 1` calls: 15 for fib(5), 21,891 for fib(20), 2,692,537 for fib(30) and **331,160,281** for fib(40). The repeated work can be removed with memoization (dynamic programming episodes).

## Backtracking: choose → explore → un-choose

All subsets of `[1, 2, 3]` (LeetCode 78): for each number, take it or skip it → 2³ = 8 subsets, O(n · 2ⁿ).

## Run it

**C#**: `cd csharp && dotnet run -c Release` · **Python**: `cd python && python main.py` · **Java**: `cd java && javac Main.java && java Main`

In Visual Studio, put a breakpoint on the base case of `Factorial`, press **F5** and open **Debug → Windows → Call Stack** (Ctrl+Alt+C).

## Practice next

- [Fibonacci Number (509)](https://leetcode.com/problems/fibonacci-number/) — recursive, then with a loop
- [Subsets (78)](https://leetcode.com/problems/subsets/)
- [Reverse Linked List (206)](https://leetcode.com/problems/reverse-linked-list/) — coming up in the linked list section

**Next episode:** Ep 8 — Linked lists.
