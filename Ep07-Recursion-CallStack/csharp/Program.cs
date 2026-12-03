// DSA: Zero to Interview - Ep 7: Recursion internals: call stack, stack memory, recursion tree
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run -c Release   (.NET 8 SDK or newer)
//
// Tip: put a breakpoint on the base case of Factorial, press F5 and open
// Debug > Windows > Call Stack (Ctrl+Alt+C) to see one frame per call.

using System;
using System.Collections.Generic;

class Program
{
    // ---------------- linear recursion: one call per call ----------------
    // n frames on the stack → O(n) time, O(n) space
    static long Factorial(int n)
    {
        if (n <= 1) return 1;            // base case
        return n * Factorial(n - 1);
    }

    // Prints the push (winding) and pop (unwinding) phases.
    static long FactorialTrace(int n, int depth = 0)
    {
        string pad = new string(' ', depth * 2);
        Console.WriteLine($"{pad}push Factorial({n})");
        long result = n <= 1 ? 1 : n * FactorialTrace(n - 1, depth + 1);
        Console.WriteLine($"{pad}pop  Factorial({n}) = {result}");
        return result;
    }

    // ---------------- branching recursion: two calls per call ----------------
    // number of calls = 2 * Fib(n + 1) - 1  → O(2ⁿ) time, but only O(n) depth (space)
    static long calls = 0;
    static long Fib(int n)
    {
        calls++;
        if (n <= 1) return n;
        return Fib(n - 1) + Fib(n - 2);
    }

    // ---------------- recursion vs iteration ----------------
    static long FibLoop(int n)           // keep only the last two numbers: O(n) time, O(1) space
    {
        long prev = 0, curr = 1;
        if (n == 0) return 0;
        for (int i = 2; i <= n; i++) (prev, curr) = (curr, prev + curr);
        return curr;
    }

    static long FibMemo(int n, Dictionary<int, long> memo)  // preview of dynamic programming: O(n)
    {
        if (n <= 1) return n;
        if (memo.TryGetValue(n, out long v)) return v;
        return memo[n] = FibMemo(n - 1, memo) + FibMemo(n - 2, memo);
    }

    // ---------------- intro to backtracking: choose → explore → un-choose ----------------
    // 2ⁿ subsets, O(n · 2ⁿ) time, O(n) depth (LeetCode 78)
    static void Subsets(int[] nums, int i, List<int> cur, List<string> output)
    {
        if (i == nums.Length)                        // a full decision
        {
            output.Add("[" + string.Join(", ", cur) + "]");
            return;
        }
        cur.Add(nums[i]);                            // choose
        Subsets(nums, i + 1, cur, output);           // explore
        cur.RemoveAt(cur.Count - 1);                 // un-choose
        Subsets(nums, i + 1, cur, output);           // explore without it
    }

    static void Check(string name, object got, object want) =>
        Console.WriteLine($"{(Equals(got, want) ? "PASS" : "FAIL")}  {name} = {got}");

    static void Main()
    {
        Console.WriteLine("== Call stack: Factorial(4) ==");
        Check("FactorialTrace(4)", FactorialTrace(4), 24L);

        Console.WriteLine("\n== Recursion tree: counting calls ==");
        calls = 0; Fib(5); Check("calls for Fib(5)", calls, 15L);
        foreach (int n in new[] { 20, 30, 40 })
        {
            calls = 0;
            long f = Fib(n);
            Console.WriteLine($"Fib({n}) = {f,11:N0}   calls = {calls:N0}");   // 21,891 · 2,692,537 · 331,160,281
        }

        Console.WriteLine("\n== Iteration and memoization ==");
        Check("FibLoop(40)", FibLoop(40), 102_334_155L);
        Check("FibMemo(40)", FibMemo(40, new Dictionary<int, long>()), 102_334_155L);

        Console.WriteLine("\n== Backtracking: all subsets of [1, 2, 3] ==");
        var output = new List<string>();
        Subsets(new[] { 1, 2, 3 }, 0, new List<int>(), output);
        foreach (string s in output) Console.WriteLine(s);
        Check("number of subsets", output.Count, 8);
    }
}
