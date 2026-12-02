// DSA: Zero to Interview - Ep 1: What is DSA + Big-O time complexity
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run -c Release   (needs the free .NET 8 SDK or newer)

using System;
using System.Collections.Generic;
using System.Diagnostics;

class Program
{
    static long steps = 0;

    // O(1): one step, whatever the size of the array
    static int GetFirst(int[] nums)
    {
        steps++;
        return nums[0];
    }

    // O(n): one pass over the array
    static int FindMax(int[] nums)
    {
        int max = nums[0];
        for (int i = 0; i < nums.Length; i++)
        {
            steps++;
            if (nums[i] > max)
                max = nums[i];
        }
        return max;
    }

    // O(n^2): a loop inside a loop compares every pair
    static bool HasDuplicateSlow(int[] nums)
    {
        for (int i = 0; i < nums.Length; i++)
        {
            for (int j = 0; j < nums.Length; j++)
            {
                steps++;
                if (i != j && nums[i] == nums[j])
                    return true;
            }
        }
        return false;
    }

    // O(log n): binary search halves the range every guess
    static int GuessNumber(int secret, int low, int high)
    {
        int guesses = 0;
        while (low <= high)
        {
            int mid = low + (high - low) / 2;
            guesses++;
            if (mid == secret) return guesses;
            if (mid < secret) low = mid + 1;
            else high = mid - 1;
        }
        return -1;
    }

    // O(n): one loop, and each HashSet check is O(1) on average
    static bool HasDuplicateFast(int[] nums)
    {
        var seen = new HashSet<int>();
        foreach (int x in nums)
        {
            steps++;
            if (!seen.Add(x))   // Add returns false if x was already there
                return true;
        }
        return false;
    }

    static int[] UniqueNumbers(int n)
    {
        var a = new int[n];
        for (int i = 0; i < n; i++) a[i] = i;
        var rng = new Random(42);
        for (int i = n - 1; i > 0; i--)
        {
            int j = rng.Next(i + 1);
            (a[i], a[j]) = (a[j], a[i]);
        }
        return a;
    }

    static void Main()
    {
        int[] small = { 7, 3, 9, 4, 6 };

        steps = 0;
        Console.WriteLine($"GetFirst  = {GetFirst(small)}   steps = {steps}   -> O(1)");
        steps = 0;
        Console.WriteLine($"FindMax   = {FindMax(small)}   steps = {steps}   -> O(n)");
        steps = 0;
        Console.WriteLine($"Duplicate = {HasDuplicateSlow(new[] { 7, 3, 9, 4 })}   steps = {steps}  -> O(n^2)");
        Console.WriteLine($"Guess 63 in 1..100 took {GuessNumber(63, 1, 100)} guesses   -> O(log n)");

        int n = 100_000;
        int[] big = UniqueNumbers(n);
        Console.WriteLine($"\nTiming with {n:N0} numbers (no duplicates, so the worst case):");

        steps = 0;
        var sw = Stopwatch.StartNew();
        bool fast = HasDuplicateFast(big);
        double fastMs = sw.Elapsed.TotalMilliseconds;
        Console.WriteLine($"  HashSet    O(n)   : {fast,-5} {steps,15:N0} steps {fastMs,10:F1} ms");

        steps = 0;
        sw.Restart();
        bool slow = HasDuplicateSlow(big);
        double slowMs = sw.Elapsed.TotalMilliseconds;
        Console.WriteLine($"  Nested     O(n^2) : {slow,-5} {steps,15:N0} steps {slowMs,10:F1} ms");
        Console.WriteLine($"  Same answer, about {slowMs / Math.Max(fastMs, 0.001):N0}x slower");
    }
}
