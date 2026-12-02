# Ep 4: Arrays — Prefix Sum (+ a two-pointer preview)

Video: *DSA Ep 4: Arrays — Prefix Sum in C#* — [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice)

The same answer can be 100× slower or faster depending on the algorithm. This episode shows why, using arrays and prefix sums.

## What's inside

| # | Problem | Idea | Time | Extra space |
|---|---------|------|------|-------------|
| 1 | Running Sum of 1d Array (LeetCode 1480) | Add the previous total, in place | O(n) | O(1) |
| 2 | Range Sum Query – Immutable (LeetCode 303) | Build prefix sums once, then `prefix[r+1] - prefix[l]` | O(n) build, O(1) per query | O(n) |
| 3 | Move Zeroes (LeetCode 283) | Two pointers: a read index and a write index | O(n) | O(1) |
| 4 | Big-O demo | Naive range sums vs prefix sums, timed | O(n) vs O(1) per query | — |

Every version prints `PASS`/`FAIL` for the examples, then the timing demo.

## Run it

**C#** (needs the free [.NET 8 SDK](https://dotnet.microsoft.com/download) or newer)
```
cd csharp
dotnet run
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

The Python demo uses fewer numbers (20,000 numbers, 2,000 queries) than C# and Java (100,000 numbers, 100,000 queries), because Python's naive loop is much slower. The speed-up you see depends on your machine.

## Practice next

- [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/)
- [Range Sum Query – Immutable](https://leetcode.com/problems/range-sum-query-immutable/)
- [Move Zeroes](https://leetcode.com/problems/move-zeroes/)

**Next episode:** Ep 5 — Arrays: Two Pointers.
