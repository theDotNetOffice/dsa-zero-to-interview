// DSA: Zero to Interview - Ep 6: Recursion, from basics to problem solving
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  dotnet run -c Release   (.NET 8 SDK or newer)
//
// Recipe for any recursive function:
//   1. Base case: the smallest input and its answer.
//   2. Trust: assume the function already works for a smaller input.
//   3. Build: use that smaller answer to answer for n.

using System;
using System.Diagnostics;

class Program
{
    static void Countdown(int n)
    {
        if (n == 0) return;              // base case
        Console.WriteLine(n);
        Countdown(n - 1);                // recursive case: smaller n
    }

    static long Factorial(int n)
    {
        if (n <= 1) return 1;            // base case: 0! = 1! = 1
        return n * Factorial(n - 1);     // n! = n × (n − 1)!
    }

    static int SumTo(int n)
    {
        if (n == 0) return 0;            // base case
        return n + SumTo(n - 1);         // 1 + 2 + … + n
    }

    static long Fib(int n)
    {
        if (n == 0) return 0;            // base case 1
        if (n == 1) return 1;            // base case 2
        return Fib(n - 1) + Fib(n - 2);  // two calls! (slow, see Ep 7)
    }

    static string Reverse(string s)
    {
        if (s.Length <= 1) return s;     // base case: "" or one character
        return Reverse(s.Substring(1)) + s[0];
    }

    static long Power(long x, int n)     // quiz: Power(2, 3) = 8
    {
        if (n == 0) return 1;
        return x * Power(x, n - 1);
    }

    // ---------------- recursion vs iteration ----------------
    static long FactorialLoop(int n)
    {
        long result = 1;
        for (int i = 2; i <= n; i++) result *= i;   // O(n) time, O(1) space
        return result;
    }

    // ---------------- common mistakes (do NOT run these) ----------------
    // static void CountdownNoBase(int n) { Console.WriteLine(n); CountdownNoBase(n - 1); }  // no base case → StackOverflowException
    // static void CountdownSameN(int n) { if (n == 0) return; CountdownSameN(n); }          // n never gets smaller → crash
    // static long FibOneBase(int n) { if (n == 1) return 1; return FibOneBase(n - 1) + FibOneBase(n - 2); } // Fib(0) → Fib(-1) … never ends
    static int SumToForgotReturn(int n)  // runs, but gives the wrong answer
    {
        if (n == 0) return 0;
        SumToForgotReturn(n - 1);        // ✘ result thrown away
        return n;
    }

    static void Check(string name, object got, object want) =>
        Console.WriteLine($"{(Equals(got, want) ? "PASS" : "FAIL")}  {name} = {got}");

    static void Main()
    {
        Countdown(5);                                   // 5 4 3 2 1
        Check("Factorial(5)", Factorial(5), 120L);
        Check("Factorial(13) fits in long", Factorial(13), 6_227_020_800L);
        Check("SumTo(5)", SumTo(5), 15);
        Check("Fib(6)", Fib(6), 8L);
        Check("Reverse(\"hello\")", Reverse("hello"), "olleh");
        Check("Power(2, 3)", Power(2, 3), 8L);
        Check("FactorialLoop(5)", FactorialLoop(5), 120L);
        Check("SumToForgotReturn(5) (bug: not 15)", SumToForgotReturn(5), 5);

        var sw = Stopwatch.StartNew();
        long f40 = Fib(40);
        Console.WriteLine($"Fib(40) = {f40}   {sw.ElapsedMilliseconds} ms   (each call makes two more calls)");
    }
}
