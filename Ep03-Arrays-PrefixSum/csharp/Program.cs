// DSA: Zero to Interview - Ep 3: Arrays + Prefix Sum
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run -c Release   (needs the free .NET 8 SDK or newer)

using System;
using System.Collections.Generic;
using System.Diagnostics;

// Range Sum Query - Immutable (LeetCode 303)
// Build prefix sums once in O(n), then answer every query in O(1).
// prefix[i] = sum of the first i numbers, so prefix[0] = 0 (n + 1 slots).
class NumArray
{
    private readonly long[] prefix;

    public NumArray(int[] nums)
    {
        prefix = new long[nums.Length + 1];
        for (int i = 0; i < nums.Length; i++)
            prefix[i + 1] = prefix[i] + nums[i];
    }

    public long SumRange(int left, int right)
        => prefix[right + 1] - prefix[left];
}

class Program
{
    // Insert value at index in an array that has free space at the end. O(n): elements shift right.
    static void InsertAt(int[] a, ref int count, int index, int value)
    {
        for (int i = count; i > index; i--)
            a[i] = a[i - 1];          // shift right, from the back
        a[index] = value;
        count++;
    }

    // Delete the element at index. O(n): elements after the gap shift left.
    static void DeleteAt(int[] a, ref int count, int index)
    {
        for (int i = index; i < count - 1; i++)
            a[i] = a[i + 1];          // shift left
        count--;
    }

    // Search an unsorted array. O(n): check one by one.
    static int IndexOf(int[] a, int count, int target)
    {
        for (int i = 0; i < count; i++)
            if (a[i] == target) return i;
        return -1;
    }

    // Running Sum of 1d Array (LeetCode 1480). O(n) time, O(1) extra space (in place).
    static int[] RunningSum(int[] nums)
    {
        for (int i = 1; i < nums.Length; i++)
            nums[i] += nums[i - 1];
        return nums;
    }

    static void Check(string name, bool ok) => Console.WriteLine($"{(ok ? "PASS" : "FAIL")}  {name}");

    static void Main()
    {
        Console.WriteLine("== 1. Array basics ==");
        int[] nums = new int[5];
        Console.WriteLine(string.Join(", ", nums));          // 0, 0, 0, 0, 0  (default values)
        nums[2] = 42;
        Console.WriteLine(nums[2]);                          // 42   O(1) read / write
        Console.WriteLine(nums.Length);                      // 5    O(1)
        foreach (int v in nums) Console.Write(v + " ");      // O(n)
        Console.WriteLine();
        try
        {
            Console.WriteLine(nums[5]);
        }
        catch (IndexOutOfRangeException e)
        {
            Console.WriteLine($"nums[5] -> {e.GetType().Name}: {e.Message}");
        }

        Console.WriteLine("\n== 2. Insert / delete / search (O(n)) ==");
        int[] a = { 3, 8, 1, 9, 0, 0 };
        int count = 4;
        InsertAt(a, ref count, 1, 7);
        Console.WriteLine(string.Join(", ", a[..count]));   // 3, 7, 8, 1, 9
        Check("InsertAt(1, 7)", string.Join(",", a[..count]) == "3,7,8,1,9");
        DeleteAt(a, ref count, 1);
        Console.WriteLine(string.Join(", ", a[..count]));   // 3, 8, 1, 9
        Check("DeleteAt(1)", string.Join(",", a[..count]) == "3,8,1,9");
        Check("IndexOf(5) = -1", IndexOf(a, count, 5) == -1);

        Console.WriteLine("\n== 3. How List<T> grows ==");
        var list = new List<int>();
        int last = -1;
        for (int i = 1; i <= 33; i++)
        {
            list.Add(i);
            if (list.Capacity != last)
            {
                Console.WriteLine($"Count {list.Count,2}   Capacity {list.Capacity,2}");
                last = list.Capacity;
            }
        }
        var sized = new List<int>(1000);   // capacity up front: no copies while adding 1000 items
        Console.WriteLine($"new List<int>(1000) -> Capacity {sized.Capacity}");

        Console.WriteLine("\n== 4. Prefix sum (LeetCode 303) + Running Sum (LeetCode 1480) ==");
        var na = new NumArray(new[] { 3, 1, 4, 1, 5 });
        Console.WriteLine(na.SumRange(1, 3));               // 6
        Check("SumRange(1, 3) = 6", na.SumRange(1, 3) == 6);
        Check("SumRange(0, 4) = 14", na.SumRange(0, 4) == 14);
        Check("RunningSum([1,2,3,4]) = [1,3,6,10]", string.Join(",", RunningSum(new[] { 1, 2, 3, 4 })) == "1,3,6,10");

        Console.WriteLine("\n== 5. Timing demo: 100,000 numbers, 100,000 range questions ==");
        var rnd = new Random(42);
        int n = 100_000, q = 100_000;
        int[] big = new int[n];
        for (int i = 0; i < n; i++) big[i] = rnd.Next(1, 1000);
        int[] L = new int[q], R = new int[q];
        for (int k = 0; k < q; k++) { L[k] = rnd.Next(n); R[k] = rnd.Next(L[k], n); }

        // Method 1: loop over every range -> O(n * q)
        var sw = Stopwatch.StartNew();
        long s1 = 0;
        for (int k = 0; k < q; k++)
            for (int i = L[k]; i <= R[k]; i++) s1 += big[i];
        Console.WriteLine($"Loop:   {sw.ElapsedMilliseconds,5} ms   total {s1}");

        // Method 2: one extra array, built once -> O(n + q)
        sw.Restart();
        long[] prefix = new long[n + 1];        // long: sums can overflow int
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + big[i];
        long s2 = 0;
        for (int k = 0; k < q; k++) s2 += prefix[R[k] + 1] - prefix[L[k]];
        Console.WriteLine($"Prefix: {sw.ElapsedMilliseconds,5} ms   total {s2}");
        Check("same total", s1 == s2);
        Console.WriteLine("(Times depend on your machine.)");
    }
}
