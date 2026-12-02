# Ep 2: Space Complexity + Best, Average and Worst Case

Video: *DSA Ep 2: Space Complexity + Best, Average, Worst Case in C#* — [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice)

Two methods reverse the same array, at the same speed. One needs 400 MB of extra memory, the other needs almost none. This episode explains why, and how to say time **and** space in an interview.

## What's inside

| Method | What it does | Time | Extra space |
|--------|--------------|------|-------------|
| `Sum` | Adds up the array with one loop | O(n) | **O(1)**: only `total` and `i` |
| `ReverseCopy` | Builds a new reversed array | O(n) | **O(n)**: `new int[n]` |
| `ReverseInPlace` | Two pointers swap from both ends | O(n) | **O(1)**: `left`, `right`, one swap |
| `SumRec` | Recursive sum: last number + sum of the rest | O(n) | **O(n)**: n frames on the call stack |
| `LinearSearch` | Checks each element until it finds the target | best O(1) · average ~n/2 · worst O(n) | O(1) |

## Run it

**C#** (needs the free [.NET 8 SDK](https://dotnet.microsoft.com/download) or newer)
```
cd csharp
dotnet run -c Release
dotnet run -c Release -- crash     # see the StackOverflowException from deep recursion
```
In Visual Studio, open **Debug > Windows > Show Diagnostic Tools** while debugging to watch Process Memory jump when `ReverseCopy` runs.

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

Memory numbers depend on your machine and runtime. What matters is the difference: the copy grows with n, the in-place version does not.

## Try it yourself

1. Double the size of `big`. How much does `ReverseCopy` need now? And `ReverseInPlace`?
2. Put a breakpoint in `SumRec`, open the **Call Stack** window and press F5 a few times. Count the frames.
3. Rewrite `SumRec` as a loop. What is its space now?
4. In `LinearSearch`, which target gives the best case? Which gives the worst?

## Interview cheat sheet

- Space complexity = the **extra** (auxiliary) memory your code creates, as the input grows.
- Recursion is not free: each waiting call uses stack space.
- Time and space can be traded: a HashSet or a cache spends memory to buy speed.
- Say both: "This is O(n) time and O(n) space. If memory is tight, I can do O(n²) time with O(1) space."
- Big-O usually means the **worst case**. Ω = best case (lower bound), Θ = tight bound.

**Next episode:** Ep 3 — Arrays basics.
