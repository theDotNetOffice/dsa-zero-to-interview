/*
 * DSA: Zero to Interview - Ep 4: Arrays - Prefix Sum
 * The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
 *
 * Run:  javac Main.java && java Main
 */
import java.util.Arrays;
import java.util.Random;

public class Main {

    // 1) Running Sum of 1d Array (LeetCode 1480)
    //    Time O(n), extra space O(1): we update the array in place.
    static int[] runningSum(int[] nums) {
        for (int i = 1; i < nums.length; i++) {
            nums[i] += nums[i - 1];
        }
        return nums;
    }

    // 2) Range Sum Query - Immutable (LeetCode 303)
    //    Build prefix sums once in O(n), then answer every query in O(1).
    //    prefix[i] = sum of the first i numbers, so prefix[0] = 0.
    static class NumArray {
        private final long[] prefix;

        NumArray(int[] nums) {
            prefix = new long[nums.length + 1];
            for (int i = 0; i < nums.length; i++) {
                prefix[i + 1] = prefix[i] + nums[i];
            }
        }

        long sumRange(int left, int right) {
            return prefix[right + 1] - prefix[left];
        }
    }

    // 3) Move Zeroes (LeetCode 283)
    //    Two pointers, in place. Time O(n), extra space O(1).
    static int[] moveZeroes(int[] nums) {
        int write = 0; // next position for a non-zero number
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != 0) {
                int tmp = nums[write];
                nums[write] = nums[read];
                nums[read] = tmp;
                write++;
            }
        }
        return nums;
    }

    // 4) Big-O demo: same answers, very different speed.
    //    Naive: add up the range every time -> O(n) per query.
    //    Prefix sums: one subtraction        -> O(1) per query.
    static long naiveSumRange(int[] nums, int left, int right) {
        long total = 0;
        for (int i = left; i <= right; i++) {
            total += nums[i];
        }
        return total;
    }

    static void bigODemo(int n, int q) {
        Random rng = new Random(42);
        int[] nums = new int[n];
        for (int i = 0; i < n; i++) nums[i] = rng.nextInt(201) - 100;
        int[][] queries = new int[q][2];
        for (int i = 0; i < q; i++) {
            int a = rng.nextInt(n), b = rng.nextInt(n);
            queries[i][0] = Math.min(a, b);
            queries[i][1] = Math.max(a, b);
        }

        long start = System.nanoTime();
        long[] naive = new long[q];
        for (int i = 0; i < q; i++) naive[i] = naiveSumRange(nums, queries[i][0], queries[i][1]);
        long naiveNs = System.nanoTime() - start;

        start = System.nanoTime();
        NumArray na = new NumArray(nums);
        long[] fast = new long[q];
        for (int i = 0; i < q; i++) fast[i] = na.sumRange(queries[i][0], queries[i][1]);
        long fastNs = System.nanoTime() - start;

        if (!Arrays.equals(naive, fast)) throw new IllegalStateException("both methods must give the same answers");
        System.out.printf("%nBig-O demo: %,d numbers, %,d range queries%n", n, q);
        System.out.printf("  Naive  O(n) per query : %8.1f ms%n", naiveNs / 1e6);
        System.out.printf("  Prefix O(1) per query : %8.1f ms%n", fastNs / 1e6);
        System.out.printf("  Same answers, about %,.0fx faster%n", (double) naiveNs / Math.max(fastNs, 1));
    }

    static void check(String name, String got, String expected) {
        boolean ok = got.equals(expected);
        System.out.println("[" + (ok ? "PASS" : "FAIL") + "] " + name + ": " + got
                + (ok ? "" : " (expected " + expected + ")"));
    }

    public static void main(String[] args) {
        System.out.println("DSA Ep 4: Arrays - Prefix Sum\n");
        check("Running sum", Arrays.toString(runningSum(new int[]{1, 2, 3, 4})), "[1, 3, 6, 10]");
        NumArray na = new NumArray(new int[]{-2, 0, 3, -5, 2, -1});
        check("Range sum (0, 2)", String.valueOf(na.sumRange(0, 2)), "1");
        check("Range sum (2, 5)", String.valueOf(na.sumRange(2, 5)), "-1");
        check("Range sum (0, 5)", String.valueOf(na.sumRange(0, 5)), "-3");
        check("Move zeroes", Arrays.toString(moveZeroes(new int[]{0, 1, 0, 3, 12})), "[1, 3, 12, 0, 0]");
        bigODemo(100_000, 100_000);
    }
}
