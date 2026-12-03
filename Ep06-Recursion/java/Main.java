// DSA: Zero to Interview - Ep 6: Recursion, from basics to problem solving
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  javac Main.java && java Main   (Java 11+)
//
// Recipe: 1) base case  2) trust the smaller call  3) build the answer for n.

import java.util.Objects;

public class Main {

    static void countdown(int n) {
        if (n == 0) return;              // base case
        System.out.println(n);
        countdown(n - 1);                // recursive case: smaller n
    }

    static long factorial(int n) {
        if (n <= 1) return 1;            // base case: 0! = 1! = 1
        return n * factorial(n - 1);
    }

    static int sumTo(int n) {
        if (n == 0) return 0;            // base case
        return n + sumTo(n - 1);
    }

    static long fib(int n) {
        if (n == 0) return 0;            // base case 1
        if (n == 1) return 1;            // base case 2
        return fib(n - 1) + fib(n - 2);  // two calls! (slow, see Ep 7)
    }

    static String reverse(String s) {
        if (s.length() <= 1) return s;   // base case
        return reverse(s.substring(1)) + s.charAt(0);
    }

    static long power(long x, int n) {   // quiz: power(2, 3) = 8
        if (n == 0) return 1;
        return x * power(x, n - 1);
    }

    static long factorialLoop(int n) {   // recursion vs iteration: O(n) time, O(1) space
        long result = 1;
        for (int i = 2; i <= n; i++) result *= i;
        return result;
    }

    static int sumToForgotReturn(int n) { // common mistake: runs, but the answer is wrong
        if (n == 0) return 0;
        sumToForgotReturn(n - 1);        // result thrown away
        return n;
    }

    static int noBase(int n) { return noBase(n - 1); }   // missing base case

    static void check(String name, Object got, Object want) {
        System.out.println((Objects.equals(got, want) ? "PASS" : "FAIL") + "  " + name + " = " + got);
    }

    public static void main(String[] args) {
        countdown(5);
        check("factorial(5)", factorial(5), 120L);
        check("factorial(13)", factorial(13), 6_227_020_800L);
        check("sumTo(5)", sumTo(5), 15);
        check("fib(6)", fib(6), 8L);
        check("reverse(\"hello\")", reverse("hello"), "olleh");
        check("power(2, 3)", power(2, 3), 8L);
        check("factorialLoop(5)", factorialLoop(5), 120L);
        check("sumToForgotReturn(5) (bug: not 15)", sumToForgotReturn(5), 5);

        long t0 = System.nanoTime();
        long f40 = fib(40);
        System.out.printf("fib(40) = %d   %d ms   (each call makes two more calls)%n", f40, (System.nanoTime() - t0) / 1_000_000);

        try {
            noBase(5);
        } catch (StackOverflowError e) {      // Java can catch it; .NET cannot catch StackOverflowException
            System.out.println("no base case -> StackOverflowError");
        }
    }
}
