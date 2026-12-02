// DSA: Zero to Interview - Ep 4: Arrays - Prefix Sum
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run   (needs the free .NET 8 SDK or newer)

using System;
using System.Diagnostics;
using System.Linq;

namespace DsaPart01;

// 2) Range Sum Query - Immutable (LeetCode 303)
//    Build prefix sums once in O(n), then answer every query in O(1).
//    prefix[i] = sum of the first i numbers, so prefix[0] = 0.
public class NumArray
{
    private readonly long[] _prefix;

    public NumArray(int[] nums)
    {
        _prefix = new long[nums.Length + 1];
        for (int i = 0; i < nums.Length; i++)
        {
            _prefix[i + 1] = _prefix[i] + nums[i];
        }
    }

    public long SumRange(int left, int right) => _prefix[right + 1] - _prefix[left];
}

public static class Program
{
    // 1) Running Sum of 1d Array (LeetCode 1480)
    //    Time O(n), extra space O(1): we update the array in place.
    public static int[] RunningSum(int[] nums)
    {
        for (int i = 1; i < nums.Length; i++)
        {
            nums[i] += nums[i - 1];
        }
        return nums;
    }

    // 3) Move Zeroes (LeetCode 283)
    //    Two pointers, in place. Time O(n), extra space O(1).
    public static int[] MoveZeroes(int[] nums)
    {
        int write = 0; // next position for a non-zero number
        for (int read = 0; read < nums.Length; read++)
        {
            if (nums[read] != 0)
            {
                (nums[write], nums[read]) = (nums[read], nums[write]);
                write++;
            }
        }
        return nums;
    }

    // 4) Big-O demo: same answers, very different speed.
    //    Naive: add up the range every time -> O(n) per query.
    //    Prefix sums: one subtraction        -> O(1) per query.
    public static long NaiveSumRange(int[] nums, int left, int right)
    {
        long total = 0;
        for (int i = left; i <= right; i++)
        {
            total += nums[i];
        }
        return total;
    }

    public static void BigODemo(int n, int q)
    {
        var rng = new Random(42);
        int[] nums = new int[n];
        for (int i = 0; i < n; i++) nums[i] = rng.Next(-100, 101);
        var queries = new (int Left, int Right)[q];
        for (int i = 0; i < q; i++)
        {
            int a = rng.Next(n), b = rng.Next(n);
            queries[i] = (Math.Min(a, b), Math.Max(a, b));
        }

        var sw = Stopwatch.StartNew();
        long[] naive = new long[q];
        for (int i = 0; i < q; i++) naive[i] = NaiveSumRange(nums, queries[i].Left, queries[i].Right);
        double naiveMs = sw.Elapsed.TotalMilliseconds;

        sw.Restart();
        var na = new NumArray(nums);
        long[] fast = new long[q];
        for (int i = 0; i < q; i++) fast[i] = na.SumRange(queries[i].Left, queries[i].Right);
        double fastMs = sw.Elapsed.TotalMilliseconds;

        if (!naive.SequenceEqual(fast)) throw new InvalidOperationException("both methods must give the same answers");
        Console.WriteLine($"\nBig-O demo: {n:N0} numbers, {q:N0} range queries");
        Console.WriteLine($"  Naive  O(n) per query : {naiveMs,8:F1} ms");
        Console.WriteLine($"  Prefix O(1) per query : {fastMs,8:F1} ms");
        Console.WriteLine($"  Same answers, about {naiveMs / Math.Max(fastMs, 0.001):N0}x faster");
    }

    private static void Check(string name, string got, string expected)
    {
        bool ok = got == expected;
        Console.WriteLine($"[{(ok ? "PASS" : "FAIL")}] {name}: {got}" + (ok ? "" : $" (expected {expected})"));
    }

    private static string Show(int[] a) => "[" + string.Join(", ", a) + "]";

    public static void Main()
    {
        Console.WriteLine("DSA Ep 4: Arrays - Prefix Sum\n");
        Check("Running sum", Show(RunningSum(new[] { 1, 2, 3, 4 })), "[1, 3, 6, 10]");
        var na = new NumArray(new[] { -2, 0, 3, -5, 2, -1 });
        Check("Range sum (0, 2)", na.SumRange(0, 2).ToString(), "1");
        Check("Range sum (2, 5)", na.SumRange(2, 5).ToString(), "-1");
        Check("Range sum (0, 5)", na.SumRange(0, 5).ToString(), "-3");
        Check("Move zeroes", Show(MoveZeroes(new[] { 0, 1, 0, 3, 12 })), "[1, 3, 12, 0, 0]");
        BigODemo(100_000, 100_000);
    }
}
