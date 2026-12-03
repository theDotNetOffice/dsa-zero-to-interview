# Ep 4: Two Pointers (Part 1 + Part 2)

Videos on [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice):
- **Part 1: Arrays – Two Pointers (complete concept)**: what a pointer is (just an index), the three patterns, complexity, when to use it.
- **Part 2: Container With Most Water (LeetCode 11)**: the problem in simple words, brute force, why we move the shorter line, a step-by-step trace and a timing demo.

## Part 1: the Two Pointers technique

Two index variables move through the array with a smart rule, instead of trying every pair. Each pointer moves at most n times, so the work is **O(n)** instead of **O(n²)**, with **O(1)** extra space.

| Pattern | Problem | Idea |
|---------|---------|------|
| 1. Both ends | Palindrome check (LeetCode 125 idea) | compare `s[left]` and `s[right]`, move both inward |
| 1. Both ends | Two Sum II, sorted (LeetCode 167) | sum too small → `left++`, too big → `right--` |
| 2. Same direction | Remove Duplicates (LeetCode 26) | slow `write`, fast `read`; copy only new values |
| 2. Same direction | Move Zeroes (LeetCode 283) | swap each non-zero into `write` |
| 3. Two arrays | Merge two sorted arrays | take the smaller value, move only that pointer: O(n + m) |

## Part 2: Container With Most Water (LeetCode 11)

`area = min(height[left], height[right]) × (right − left)`

- **Brute force:** try every pair, O(n²) time. 9 lines = 36 pairs; 100,000 lines ≈ 5 billion pairs.
- **Two pointers:** start with the widest container and **always move the pointer at the shorter line**. The shorter line limits the height, and every other container that uses it is narrower, so it can never beat the area already measured. O(n) time, O(1) space.

Example `[1, 8, 6, 2, 5, 4, 8, 3, 7]` → areas 8, 49, 18, 40, 16, 15, 4, 6 → **49**.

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

Every version prints `PASS`/`FAIL` for the examples, then a timing demo of brute force vs two pointers. C# and Java use 100,000 heights; the brute force takes several seconds there. Python uses 3,000 heights because its plain loops are much slower. Timings depend on your machine.

## Practice next

- [Valid Palindrome (125)](https://leetcode.com/problems/valid-palindrome/)
- [Two Sum II – Input Array Is Sorted (167)](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
- [Remove Duplicates from Sorted Array (26)](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- [Move Zeroes (283)](https://leetcode.com/problems/move-zeroes/)
- [Container With Most Water (11)](https://leetcode.com/problems/container-with-most-water/)
- Challenge: [Trapping Rain Water (42)](https://leetcode.com/problems/trapping-rain-water/)

**Next episode:** Ep 5 — Strings.
