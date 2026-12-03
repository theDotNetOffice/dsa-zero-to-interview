// DSA: Zero to Interview - Ep 4: Two Pointers
//   Part 1: the Two Pointers technique (palindrome, Two Sum II, Remove Duplicates, Move Zeroes, merge)
//   Part 2: Container With Most Water (LeetCode 11)
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run -c Release   (needs the free .NET 8 SDK or newer)

using System;
using System.Diagnostics;

class Program
{
    // ---------------- Part 1 · Pattern 1: from both ends ----------------

    // Valid Palindrome idea (LeetCode 125, simplified: exact characters). O(n) time, O(1) space.
    static bool IsPalindrome(string s)
    {
        int left = 0, right = s.Length - 1;
        while (left < right)
        {
            if (s[left] != s[right]) return false;
            left++;
            right--;
        }
        return true;
    }

    // Two Sum II - Input Array Is Sorted (LeetCode 167). Returns 0-based indexes. O(n) time, O(1) space.
    static int[] TwoSum(int[] nums, int target)
    {
        int left = 0, right = nums.Length - 1;
        while (left < right)
        {
            int sum = nums[left] + nums[right];
            if (sum == target) return new[] { left, right };
            if (sum < target) left++;      // need a bigger sum
            else right--;                  // need a smaller sum
        }
        return new[] { -1, -1 };
    }

    // ---------------- Part 1 · Pattern 2: same direction (slow write, fast read) ----------------

    // Remove Duplicates from Sorted Array (LeetCode 26). Returns the number of unique values.
    static int RemoveDuplicates(int[] nums)
    {
        if (nums.Length == 0) return 0;
        int write = 1;
        for (int read = 1; read < nums.Length; read++)
        {
            if (nums[read] != nums[write - 1])
            {
                nums[write] = nums[read];
                write++;
            }
        }
        return write;
    }

    // Move Zeroes (LeetCode 283). Keeps the order of non-zero values.
    static void MoveZeroes(int[] nums)
    {
        int write = 0;
        for (int read = 0; read < nums.Length; read++)
        {
            if (nums[read] != 0)
            {
                (nums[write], nums[read]) = (nums[read], nums[write]);
                write++;
            }
        }
    }

    // ---------------- Part 1 · Pattern 3: one pointer in each array ----------------

    // Merge two sorted arrays (the merge step of merge sort). O(n + m) time.
    static int[] MergeSorted(int[] a, int[] b)
    {
        var result = new int[a.Length + b.Length];
        int i = 0, j = 0, k = 0;
        while (i < a.Length && j < b.Length)
            result[k++] = a[i] <= b[j] ? a[i++] : b[j++];
        while (i < a.Length) result[k++] = a[i++];
        while (j < b.Length) result[k++] = b[j++];
        return result;
    }

    // ---------------- Part 2 · Container With Most Water (LeetCode 11) ----------------

    // Brute force: try every pair. O(n²) time, O(1) space.
    static int MaxAreaBrute(int[] height)
    {
        int best = 0;
        for (int i = 0; i < height.Length; i++)
            for (int j = i + 1; j < height.Length; j++)
                best = Math.Max(best, Math.Min(height[i], height[j]) * (j - i));
        return best;
    }

    // Two pointers: start widest, always move the shorter line. O(n) time, O(1) space.
    static int MaxArea(int[] height)
    {
        int left = 0, right = height.Length - 1, best = 0;
        while (left < right)
        {
            int area = Math.Min(height[left], height[right]) * (right - left);
            best = Math.Max(best, area);
            if (height[left] < height[right]) left++;
            else right--;
        }
        return best;
    }

    static void Check(string name, bool ok) => Console.WriteLine($"{(ok ? "PASS" : "FAIL")}  {name}");

    static void Main()
    {
        Console.WriteLine("== Part 1: Two Pointers ==");
        Check("IsPalindrome(\"racecar\") = true", IsPalindrome("racecar"));
        Check("IsPalindrome(\"hello\") = false", !IsPalindrome("hello"));
        Check("TwoSum([2,3,5,7,11,15], 16) = [2, 4]", string.Join(",", TwoSum(new[] { 2, 3, 5, 7, 11, 15 }, 16)) == "2,4");

        int[] d = { 1, 1, 2, 2, 2, 3, 4, 4 };
        int k = RemoveDuplicates(d);
        Console.WriteLine($"RemoveDuplicates -> {k}: {string.Join(", ", d[..k])}");
        Check("RemoveDuplicates = 4 (1, 2, 3, 4)", k == 4 && string.Join(",", d[..k]) == "1,2,3,4");

        int[] z = { 0, 1, 0, 3, 12 };
        MoveZeroes(z);
        Console.WriteLine($"MoveZeroes -> {string.Join(", ", z)}");
        Check("MoveZeroes = [1, 3, 12, 0, 0]", string.Join(",", z) == "1,3,12,0,0");
        Check("MergeSorted([1,4,7], [2,3,9]) = [1,2,3,4,7,9]", string.Join(",", MergeSorted(new[] { 1, 4, 7 }, new[] { 2, 3, 9 })) == "1,2,3,4,7,9");

        Console.WriteLine("\n== Part 2: Container With Most Water ==");
        int[] h = { 1, 8, 6, 2, 5, 4, 8, 3, 7 };
        Check("MaxAreaBrute(example) = 49", MaxAreaBrute(h) == 49);
        Check("MaxArea(example) = 49", MaxArea(h) == 49);
        Check("MaxArea([4,3,2,1,4]) = 16", MaxArea(new[] { 4, 3, 2, 1, 4 }) == 16);

        Console.WriteLine("\nTiming demo: 100,000 random heights (brute force takes a few seconds)...");
        var rnd = new Random(42);
        int n = 100_000;
        int[] big = new int[n];
        for (int i = 0; i < n; i++) big[i] = rnd.Next(1, 10001);

        var sw = Stopwatch.StartNew();
        int b1 = MaxAreaBrute(big);
        Console.WriteLine($"Brute force:  {sw.ElapsedMilliseconds,8} ms   best {b1}");

        sw.Restart();
        int b2 = MaxArea(big);
        Console.WriteLine($"Two pointers: {sw.Elapsed.TotalMilliseconds,8:F2} ms   best {b2}");
        Check("same answer", b1 == b2);
        Console.WriteLine("(Times depend on your machine.)");
    }
}
