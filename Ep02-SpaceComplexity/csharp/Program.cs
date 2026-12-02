// DSA: Zero to Interview · Ep 2 · Space complexity + best, average, worst case
// The DotNet Office · https://www.youtube.com/@TheDotNetOffice
using System;
using System.Linq;

class Program
{
    // O(n) time, O(1) extra space: only `total` and `i`, whatever the size of nums.
    static long Sum(int[] nums)
    {
        long total = 0;
        for (int i = 0; i < nums.Length; i++)
            total += nums[i];
        return total;
    }

    // O(n) time, O(n) extra space: `new int[n]` allocates n more numbers.
    static int[] ReverseCopy(int[] nums)
    {
        int n = nums.Length;
        int[] result = new int[n];
        for (int i = 0; i < n; i++)
            result[i] = nums[n - 1 - i];
        return result;
    }

    // O(n) time, O(1) extra space: two pointers and a swap.
    static void ReverseInPlace(int[] nums)
    {
        int left = 0, right = nums.Length - 1;
        while (left < right)
        {
            (nums[left], nums[right]) = (nums[right], nums[left]);
            left++; right--;
        }
    }

    // O(n) time, O(n) extra space: n frames wait on the call stack.
    static long SumRec(int[] nums, int n)
    {
        if (n == 0) return 0;
        return nums[n - 1] + SumRec(nums, n - 1);
    }

    // Best case O(1) (first element), worst case O(n) (last or missing), average about n/2 → O(n).
    static int LinearSearch(int[] nums, int target, out int steps)
    {
        steps = 0;
        for (int i = 0; i < nums.Length; i++)
        {
            steps++;
            if (nums[i] == target) return i;
        }
        return -1;
    }

    static void Main(string[] args)
    {
        int[] nums = { 4, 8, 15, 16, 23, 42 };
        Console.WriteLine($"Sum            = {Sum(nums)}");
        Console.WriteLine($"SumRec         = {SumRec(nums, nums.Length)}");
        Console.WriteLine($"ReverseCopy    = [{string.Join(", ", ReverseCopy(nums))}]");
        ReverseInPlace(nums);
        Console.WriteLine($"ReverseInPlace = [{string.Join(", ", nums)}]");

        // Memory: watch the Diagnostic Tools window (Debug > Windows > Show Diagnostic Tools)
        long before = GC.GetTotalMemory(true);
        int[] big = new int[10_000_000];
        long afterInput = GC.GetTotalMemory(true);
        int[] copy = ReverseCopy(big);
        long afterCopy = GC.GetTotalMemory(true);
        ReverseInPlace(big);
        long afterInPlace = GC.GetTotalMemory(true);
        Console.WriteLine();
        Console.WriteLine($"Input array (10 million ints): +{(afterInput - before) / 1_000_000} MB");
        Console.WriteLine($"ReverseCopy  extra memory    : +{(afterCopy - afterInput) / 1_000_000} MB   O(n) space");
        Console.WriteLine($"ReverseInPlace extra memory  : +{(afterInPlace - afterCopy) / 1_000_000} MB   O(1) space");
        GC.KeepAlive(copy);

        // Best, average, worst case
        Console.WriteLine();
        int[] data = Enumerable.Range(1, 1000).ToArray();
        foreach (int target in new[] { 1, 500, 5000 })
        {
            LinearSearch(data, target, out int steps);
            Console.WriteLine($"target {target,4}: {steps,4} steps");
        }

        // Recursion uses stack space. Run with:  dotnet run -c Release -- crash
        if (args.Length > 0 && args[0] == "crash")
        {
            int[] deep = new int[1_000_000];
            Console.WriteLine(SumRec(deep, deep.Length));   // StackOverflowException
        }
    }
}
