// DSA: Zero to Interview - Ep 5: Strings, from basics to interview problems
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run -c Release   (.NET 8 SDK or newer)

using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Text;

class Program
{
    // ---------------- Pattern 1: frequency counting ----------------
    // Count each lowercase letter with an int[26]: index = c - 'a'. O(n) time, O(1) space.
    static int[] CountLetters(string s)
    {
        int[] count = new int[26];
        foreach (char c in s) count[c - 'a']++;
        return count;
    }

    // Any characters: use a Dictionary<char, int>.
    static Dictionary<char, int> CountChars(string s)
    {
        var count = new Dictionary<char, int>();
        foreach (char c in s) count[c] = count.GetValueOrDefault(c) + 1;
        return count;
    }

    // LeetCode 387: index of the first character that appears once, or -1. Two passes, O(n).
    static int FirstUniqChar(string s)
    {
        int[] count = CountLetters(s);
        for (int i = 0; i < s.Length; i++)
            if (count[s[i] - 'a'] == 1) return i;
        return -1;
    }

    // ---------------- Pattern 2: anagrams ----------------
    // LeetCode 242: +1 for s, -1 for t, then every count must be zero. O(n) time, O(1) space.
    static bool IsAnagram(string s, string t)
    {
        if (s.Length != t.Length) return false;
        int[] count = new int[26];
        for (int i = 0; i < s.Length; i++)
        {
            count[s[i] - 'a']++;
            count[t[i] - 'a']--;
        }
        foreach (int c in count)
            if (c != 0) return false;
        return true;
    }

    // ---------------- Pattern 3: palindromes with two pointers ----------------
    // LeetCode 125: skip non letters/digits, compare in lower case. O(n) time, O(1) space.
    static bool IsPalindrome(string s)
    {
        int left = 0, right = s.Length - 1;
        while (left < right)
        {
            if (!char.IsLetterOrDigit(s[left])) { left++; continue; }
            if (!char.IsLetterOrDigit(s[right])) { right--; continue; }
            if (char.ToLower(s[left]) != char.ToLower(s[right]))
                return false;
            left++; right--;
        }
        return true;
    }

    // ---------------- Pattern 4: reversing ----------------
    // LeetCode 344 idea: strings are immutable, so reverse a char[] with two pointers.
    static string ReverseString(string s)
    {
        char[] a = s.ToCharArray();
        int left = 0, right = a.Length - 1;
        while (left < right)
        {
            (a[left], a[right]) = (a[right], a[left]);
            left++; right--;
        }
        return new string(a);
    }

    // LeetCode 151: split (removing empty entries), reverse, join. O(n) time, O(n) space.
    static string ReverseWords(string s)
    {
        string[] words = s.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        Array.Reverse(words);
        return string.Join(" ", words);
    }

    // Without Split: reverse the whole char[], then reverse each word back.
    static string ReverseWordsNoSplit(string s)
    {
        char[] a = s.Trim().ToCharArray();
        Reverse(a, 0, a.Length - 1);
        int start = 0;
        for (int i = 0; i <= a.Length; i++)
        {
            if (i == a.Length || a[i] == ' ')
            {
                Reverse(a, start, i - 1);
                start = i + 1;
            }
        }
        // collapse multiple spaces into one
        var sb = new StringBuilder();
        foreach (char c in a)
            if (c != ' ' || (sb.Length > 0 && sb[sb.Length - 1] != ' ')) sb.Append(c);
        return sb.ToString();
    }

    static void Reverse(char[] a, int left, int right)
    {
        while (left < right) { (a[left], a[right]) = (a[right], a[left]); left++; right--; }
    }

    // ---------------- checks + demos ----------------
    static void Check(string name, object got, object want) =>
        Console.WriteLine($"{(Equals(got, want) ? "PASS" : "FAIL")}  {name} = {got}");

    static void Main()
    {
        Console.WriteLine("== Immutability + common methods ==");
        string s = "  Hello, World  ";
        Console.WriteLine(s.Length);                       // 16
        Console.WriteLine(s.Trim().ToUpper());             // HELLO, WORLD
        string t = s.Trim();
        Console.WriteLine(t.Substring(0, 5));              // Hello
        Console.WriteLine(t.IndexOf("World"));             // 7
        Console.WriteLine(t.Contains("C#"));               // False
        Console.WriteLine(string.Join(" | ", t.Split(", ")));                         // Hello | World
        Console.WriteLine(string.Equals("abc", "ABC", StringComparison.OrdinalIgnoreCase)); // True
        // s[0] = 'j';   // does not compile: CS0200, strings are read only (immutable)
        char[] chars = "hello".ToCharArray(); chars[0] = 'j';
        Check("new string(chars)", new string(chars), "jello");

        Console.WriteLine("\n== Patterns ==");
        int[] cnt = CountLetters("banana");
        Check("banana a,b,n", $"{cnt['a' - 'a']},{cnt['b' - 'a']},{cnt['n' - 'a']}", "3,1,2");
        Check("CountChars(\"a-a!\")['a']", CountChars("a-a!")['a'], 2);
        Check("FirstUniqChar(\"leetcode\")", FirstUniqChar("leetcode"), 0);
        Check("FirstUniqChar(\"loveleetcode\")", FirstUniqChar("loveleetcode"), 2);
        Check("FirstUniqChar(\"aabb\")", FirstUniqChar("aabb"), -1);
        Check("IsAnagram(\"listen\", \"silent\")", IsAnagram("listen", "silent"), true);
        Check("IsAnagram(\"rat\", \"car\")", IsAnagram("rat", "car"), false);
        Check("IsPalindrome(\"A man, a plan, a canal: Panama\")", IsPalindrome("A man, a plan, a canal: Panama"), true);
        Check("IsPalindrome(\"race a car\")", IsPalindrome("race a car"), false);
        Check("ReverseString(\"hello\")", ReverseString("hello"), "olleh");
        Check("ReverseWords(\"  the sky is  blue \")", ReverseWords("  the sky is  blue "), "blue is sky the");
        Check("ReverseWordsNoSplit(\"  the sky is  blue \")", ReverseWordsNoSplit("  the sky is  blue "), "blue is sky the");

        Console.WriteLine("\n== Timing: string += vs StringBuilder (100,000 appends) ==");
        const int N = 100_000;
        var sw = Stopwatch.StartNew();
        string s1 = "";
        for (int i = 0; i < N; i++) s1 += "a";               // copies the whole string every time: O(n²)
        Console.WriteLine($"string +=      {sw.ElapsedMilliseconds,6} ms   length {s1.Length}");
        sw.Restart();
        var sb = new StringBuilder();
        for (int i = 0; i < N; i++) sb.Append('a');          // amortized O(1) per append
        string s2 = sb.ToString();
        Console.WriteLine($"StringBuilder  {sw.ElapsedMilliseconds,6} ms   length {s2.Length}");
        Console.WriteLine("(timings depend on your machine)");
    }
}
