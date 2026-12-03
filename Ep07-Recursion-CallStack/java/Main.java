// DSA: Zero to Interview - Ep 7: Recursion internals: call stack, stack memory, recursion tree
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  javac Main.java && java Main   (Java 11+)

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;

public class Main {

    // ---------------- linear recursion: O(n) time, O(n) stack space ----------------
    static long factorial(int n) {
        if (n <= 1) return 1;            // base case
        return n * factorial(n - 1);
    }

    static long factorialTrace(int n, int depth) {     // push = winding, pop = unwinding
        String pad = "  ".repeat(depth);
        System.out.println(pad + "push factorial(" + n + ")");
        long result = n <= 1 ? 1 : n * factorialTrace(n - 1, depth + 1);
        System.out.println(pad + "pop  factorial(" + n + ") = " + result);
        return result;
    }

    // ---------------- branching recursion: O(2^n) time, O(n) depth ----------------
    static long calls = 0;
    static long fib(int n) {
        calls++;
        if (n <= 1) return n;
        return fib(n - 1) + fib(n - 2);
    }

    // ---------------- recursion vs iteration ----------------
    static long fibLoop(int n) {         // O(n) time, O(1) space
        if (n == 0) return 0;
        long prev = 0, curr = 1;
        for (int i = 2; i <= n; i++) { long next = prev + curr; prev = curr; curr = next; }
        return curr;
    }

    static long fibMemo(int n, Map<Integer, Long> memo) {   // memoization preview: O(n)
        if (n <= 1) return n;
        Long v = memo.get(n);
        if (v != null) return v;
        long r = fibMemo(n - 1, memo) + fibMemo(n - 2, memo);
        memo.put(n, r);
        return r;
    }

    // ---------------- intro to backtracking (LeetCode 78) ----------------
    static void subsets(int[] nums, int i, List<Integer> cur, List<String> output) {
        if (i == nums.length) {                      // a full decision
            output.add(cur.toString());
            return;
        }
        cur.add(nums[i]);                            // choose
        subsets(nums, i + 1, cur, output);           // explore
        cur.remove(cur.size() - 1);                  // un-choose
        subsets(nums, i + 1, cur, output);           // explore without it
    }

    static void check(String name, Object got, Object want) {
        System.out.println((Objects.equals(got, want) ? "PASS" : "FAIL") + "  " + name + " = " + got);
    }

    public static void main(String[] args) {
        System.out.println("== Call stack: factorial(4) ==");
        check("factorialTrace(4)", factorialTrace(4, 0), 24L);

        System.out.println("\n== Recursion tree: counting calls ==");
        calls = 0; fib(5); check("calls for fib(5)", calls, 15L);
        for (int n : new int[] { 20, 30, 40 }) {
            calls = 0;
            long f = fib(n);
            System.out.printf("fib(%d) = %,11d   calls = %,d%n", n, f, calls);
        }

        System.out.println("\n== Iteration and memoization ==");
        check("fibLoop(40)", fibLoop(40), 102_334_155L);
        check("fibMemo(40)", fibMemo(40, new HashMap<>()), 102_334_155L);

        System.out.println("\n== Backtracking: all subsets of [1, 2, 3] ==");
        List<String> out = new ArrayList<>();
        subsets(new int[] { 1, 2, 3 }, 0, new ArrayList<>(), out);
        out.forEach(System.out::println);
        check("number of subsets", out.size(), 8);
    }
}
