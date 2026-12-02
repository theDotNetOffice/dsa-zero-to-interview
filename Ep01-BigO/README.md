# Ep 1: What is DSA + Big-O Time Complexity

Video: *DSA Ep 1: What is DSA + Big-O Explained in C#* — [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice)

Two methods give the same answer, but one is thousands of times slower. This episode explains why, by counting steps instead of seconds.

## What's inside

| Method | What it does | Big-O | Steps for the small example |
|--------|--------------|-------|-----------------------------|
| `GetFirst` | Returns the first element | **O(1)** constant | 1 |
| `FindMax` | Finds the largest number in one pass | **O(n)** linear | 5 (for 5 numbers) |
| `HasDuplicateSlow` | Compares every pair with a loop inside a loop | **O(n²)** quadratic | 16 (for 4 numbers) |
| `GuessNumber` | Binary search: guesses the middle, halves the range | **O(log n)** logarithmic | 6 guesses to find 63 in 1–100 |
| `HasDuplicateFast` | One loop with a HashSet | **O(n)** linear | — |

Each method increases a `steps` counter, so you can see the growth for yourself. The program then times both duplicate checkers on 100,000 numbers.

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

The slow O(n²) check on 100,000 numbers takes several seconds in C# and Java; that is the point of the demo. Python uses 5,000 numbers so it finishes quickly. Your timings depend on your machine, and that is exactly why we count steps instead of seconds.

## Try it yourself

1. Change `n` from 100,000 to 200,000. The HashSet version takes about 2× longer; the nested-loop version takes about 4× longer. Why?
2. Put a breakpoint inside `FindMax` and watch `i` and `steps` change.
3. In `GuessNumber`, search for 1 and for 100. How many guesses does each take?

## Big-O rules from the video

1. Drop constants: O(2n) → O(n)
2. Drop smaller terms: O(n² + n) → O(n²)
3. Think worst case

**Next episode:** Ep 2 — Space complexity + best, average and worst case.
