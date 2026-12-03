# Ep 3: Arrays + Prefix Sum

Video: *DSA Ep 3: Arrays + Prefix Sum in C#: 900× Faster Range Sums* — [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice)

One array, 100,000 numbers and 100,000 "sum from l to r" questions. The obvious loop takes seconds; one extra array, built once, answers them all in milliseconds. This episode starts from how an array sits in memory and ends with that trick: **prefix sums**.

## What's inside

| # | Topic | Idea | Time | Extra space |
|---|-------|------|------|-------------|
| 1 | Array basics | One continuous block; address = start + index × size; default values; `IndexOutOfRangeException` | O(1) access | — |
| 2 | Insert / delete / search | Elements shift right (insert) or left (delete); unsorted search checks one by one | O(n) | O(1) |
| 3 | How `List<T>` grows | Full? Allocate 2× and copy. Copies are rare, so `Add` is **amortized O(1)** | amortized O(1) | — |
| 4 | Range Sum Query – Immutable (LeetCode 303) | `prefix[i]` = sum of the first i numbers; `sum(l, r) = prefix[r + 1] - prefix[l]` | O(n) build, O(1) per query | O(n) |
| 5 | Running Sum of 1d Array (LeetCode 1480) | `nums[i] += nums[i - 1]`, in place | O(n) | O(1) |
| 6 | Timing demo | Loop per range vs prefix sum, same total | O(n·q) vs O(n + q) | O(n) |

Every version prints `PASS`/`FAIL` for the examples, then the timing demo. Use `long` for prefix sums: 100,000 numbers up to 1,000,000 can reach 10¹¹, far past `int.MaxValue` (2,147,483,647).

## Run it

**C#** (needs the free [.NET 8 SDK](https://dotnet.microsoft.com/download) or newer)
```
cd csharp
dotnet run -c Release
```

**Python** (3.8+)
```
cd python
python main.py
```

**Java** (11+)
```
cd java
javac Main.java
java Main
```

The Python demo uses fewer numbers (20,000 numbers, 2,000 queries) than C# and Java (100,000 numbers, 100,000 queries), because Python's plain loop is much slower. Java has no public `ArrayList` capacity, so it uses a tiny doubling list to print the growth. Python lists over-allocate by about 12.5%, not 2×, but `append` is still amortized O(1). Timings depend on your machine.

## Practice next

- [Running Sum of 1d Array (1480)](https://leetcode.com/problems/running-sum-of-1d-array/)
- [Range Sum Query – Immutable (303)](https://leetcode.com/problems/range-sum-query-immutable/)
- [Subarray Sum Equals K (560)](https://leetcode.com/problems/subarray-sum-equals-k/): prefix sums + a HashMap, coming in the Hashing episodes

**Next episode:** Ep 4 — Two pointers.
