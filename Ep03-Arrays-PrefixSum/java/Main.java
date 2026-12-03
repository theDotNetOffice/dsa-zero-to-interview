// DSA: Zero to Interview - Ep 3: Arrays + Prefix Sum
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  javac Main.java && java Main   (Java 11+)

import java.util.Arrays;
import java.util.Random;

public class Main {

    // Range Sum Query - Immutable (LeetCode 303). O(n) build, O(1) per query.
    static class NumArray {
        private final long[] prefix;          // n + 1 slots, prefix[0] = 0

        NumArray(int[] nums) {
            prefix = new long[nums.length + 1];
            for (int i = 0; i < nums.length; i++)
                prefix[i + 1] = prefix[i] + nums[i];
        }

        long sumRange(int left, int right) {
            return prefix[right + 1] - prefix[left];
        }
    }

    // Insert into an array with free space at the end. O(n): shift right. Returns the new count.
    static int insertAt(int[] a, int count, int index, int value) {
        for (int i = count; i > index; i--)
            a[i] = a[i - 1];
        a[index] = value;
        return count + 1;
    }

    // Delete at index. O(n): shift left. Returns the new count.
    static int deleteAt(int[] a, int count, int index) {
        for (int i = index; i < count - 1; i++)
            a[i] = a[i + 1];
        return count - 1;
    }

    // Search an unsorted array. O(n).
    static int indexOf(int[] a, int count, int target) {
        for (int i = 0; i < count; i++)
            if (a[i] == target) return i;
        return -1;
    }

    // Running Sum of 1d Array (LeetCode 1480). O(n) time, O(1) extra space.
    static int[] runningSum(int[] nums) {
        for (int i = 1; i < nums.length; i++)
            nums[i] += nums[i - 1];
        return nums;
    }

    // A tiny dynamic array that doubles like ArrayList / List<T>, so we can print its capacity.
    static class IntList {
        int[] data = new int[0];
        int count = 0;

        void add(int v) {
            if (count == data.length)
                data = Arrays.copyOf(data, data.length == 0 ? 4 : data.length * 2);   // O(n) copy, but rare
            data[count++] = v;
        }
    }

    static void check(String name, boolean ok) {
        System.out.println((ok ? "PASS" : "FAIL") + "  " + name);
    }

    public static void main(String[] args) {
        System.out.println("== 1. Array basics ==");
        int[] nums = new int[5];
        System.out.println(Arrays.toString(nums));    // [0, 0, 0, 0, 0]
        nums[2] = 42;
        System.out.println(nums[2] + " " + nums.length);   // 42 5   (O(1))
        try {
            System.out.println(nums[5]);
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("nums[5] -> " + e.getClass().getSimpleName() + ": " + e.getMessage());
        }

        System.out.println("\n== 2. Insert / delete / search (O(n)) ==");
        int[] a = {3, 8, 1, 9, 0, 0};
        int count = insertAt(a, 4, 1, 7);
        System.out.println(Arrays.toString(Arrays.copyOf(a, count)));
        check("insertAt(1, 7)", Arrays.equals(Arrays.copyOf(a, count), new int[]{3, 7, 8, 1, 9}));
        count = deleteAt(a, count, 1);
        check("deleteAt(1)", Arrays.equals(Arrays.copyOf(a, count), new int[]{3, 8, 1, 9}));
        check("indexOf(5) = -1", indexOf(a, count, 5) == -1);

        System.out.println("\n== 3. How a dynamic array grows (like ArrayList / List<T>) ==");
        IntList list = new IntList();
        int last = -1;
        for (int i = 1; i <= 33; i++) {
            list.add(i);
            if (list.data.length != last) {
                System.out.printf("Count %2d   Capacity %2d%n", list.count, list.data.length);
                last = list.data.length;
            }
        }

        System.out.println("\n== 4. Prefix sum (LeetCode 303) + Running Sum (LeetCode 1480) ==");
        NumArray na = new NumArray(new int[]{3, 1, 4, 1, 5});
        System.out.println(na.sumRange(1, 3));   // 6
        check("sumRange(1, 3) = 6", na.sumRange(1, 3) == 6);
        check("sumRange(0, 4) = 14", na.sumRange(0, 4) == 14);
        check("runningSum([1,2,3,4]) = [1,3,6,10]", Arrays.equals(runningSum(new int[]{1, 2, 3, 4}), new int[]{1, 3, 6, 10}));

        System.out.println("\n== 5. Timing demo: 100,000 numbers, 100,000 range questions ==");
        Random rnd = new Random(42);
        int n = 100_000, q = 100_000;
        int[] big = new int[n];
        for (int i = 0; i < n; i++) big[i] = 1 + rnd.nextInt(999);
        int[] L = new int[q], R = new int[q];
        for (int k = 0; k < q; k++) {
            L[k] = rnd.nextInt(n);
            R[k] = L[k] + rnd.nextInt(n - L[k]);
        }

        long t = System.nanoTime();
        long s1 = 0;
        for (int k = 0; k < q; k++)
            for (int i = L[k]; i <= R[k]; i++) s1 += big[i];
        System.out.printf("Loop:   %5d ms   total %d%n", (System.nanoTime() - t) / 1_000_000, s1);

        t = System.nanoTime();
        long[] prefix = new long[n + 1];        // long: sums can overflow int
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + big[i];
        long s2 = 0;
        for (int k = 0; k < q; k++) s2 += prefix[R[k] + 1] - prefix[L[k]];
        System.out.printf("Prefix: %5d ms   total %d%n", (System.nanoTime() - t) / 1_000_000, s2);
        check("same total", s1 == s2);
        System.out.println("(Times depend on your machine.)");
    }
}
