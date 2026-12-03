// DSA: Zero to Interview - Ep 4: Two Pointers
//   Part 1: the Two Pointers technique   |   Part 2: Container With Most Water (LeetCode 11)
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  javac Main.java && java Main   (Java 11+)

import java.util.Arrays;
import java.util.Random;

public class Main {

    // ---------------- Part 1 · Pattern 1: from both ends ----------------
    static boolean isPalindrome(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) return false;
            left++;
            right--;
        }
        return true;
    }

    // Two Sum II (LeetCode 167), sorted input, 0-based indexes. O(n) time, O(1) space.
    static int[] twoSum(int[] nums, int target) {
        int left = 0, right = nums.length - 1;
        while (left < right) {
            int sum = nums[left] + nums[right];
            if (sum == target) return new int[]{left, right};
            if (sum < target) left++;
            else right--;
        }
        return new int[]{-1, -1};
    }

    // ---------------- Part 1 · Pattern 2: same direction ----------------
    // Remove Duplicates from Sorted Array (LeetCode 26).
    static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int write = 1;
        for (int read = 1; read < nums.length; read++) {
            if (nums[read] != nums[write - 1]) {
                nums[write] = nums[read];
                write++;
            }
        }
        return write;
    }

    // Move Zeroes (LeetCode 283).
    static void moveZeroes(int[] nums) {
        int write = 0;
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != 0) {
                int tmp = nums[write]; nums[write] = nums[read]; nums[read] = tmp;
                write++;
            }
        }
    }

    // ---------------- Part 1 · Pattern 3: one pointer in each array ----------------
    static int[] mergeSorted(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) out[k++] = a[i] <= b[j] ? a[i++] : b[j++];
        while (i < a.length) out[k++] = a[i++];
        while (j < b.length) out[k++] = b[j++];
        return out;
    }

    // ---------------- Part 2 · Container With Most Water ----------------
    static int maxAreaBrute(int[] height) {          // O(n²)
        int best = 0;
        for (int i = 0; i < height.length; i++)
            for (int j = i + 1; j < height.length; j++)
                best = Math.max(best, Math.min(height[i], height[j]) * (j - i));
        return best;
    }

    static int maxArea(int[] height) {               // O(n): move the shorter line
        int left = 0, right = height.length - 1, best = 0;
        while (left < right) {
            int area = Math.min(height[left], height[right]) * (right - left);
            best = Math.max(best, area);
            if (height[left] < height[right]) left++;
            else right--;
        }
        return best;
    }

    static void check(String name, boolean ok) {
        System.out.println((ok ? "PASS" : "FAIL") + "  " + name);
    }

    public static void main(String[] args) {
        System.out.println("== Part 1: Two Pointers ==");
        check("isPalindrome(\"racecar\") = true", isPalindrome("racecar"));
        check("isPalindrome(\"hello\") = false", !isPalindrome("hello"));
        check("twoSum([2,3,5,7,11,15], 16) = [2, 4]", Arrays.equals(twoSum(new int[]{2, 3, 5, 7, 11, 15}, 16), new int[]{2, 4}));
        int[] d = {1, 1, 2, 2, 2, 3, 4, 4};
        int k = removeDuplicates(d);
        check("removeDuplicates = 4 (1, 2, 3, 4)", k == 4 && Arrays.equals(Arrays.copyOf(d, k), new int[]{1, 2, 3, 4}));
        int[] z = {0, 1, 0, 3, 12};
        moveZeroes(z);
        check("moveZeroes = [1, 3, 12, 0, 0]", Arrays.equals(z, new int[]{1, 3, 12, 0, 0}));
        check("mergeSorted([1,4,7], [2,3,9])", Arrays.equals(mergeSorted(new int[]{1, 4, 7}, new int[]{2, 3, 9}), new int[]{1, 2, 3, 4, 7, 9}));

        System.out.println("\n== Part 2: Container With Most Water ==");
        int[] h = {1, 8, 6, 2, 5, 4, 8, 3, 7};
        check("maxAreaBrute(example) = 49", maxAreaBrute(h) == 49);
        check("maxArea(example) = 49", maxArea(h) == 49);
        check("maxArea([4,3,2,1,4]) = 16", maxArea(new int[]{4, 3, 2, 1, 4}) == 16);

        int n = 100_000;
        System.out.println("\nTiming demo: 100,000 random heights (brute force takes a few seconds)...");
        Random rnd = new Random(42);
        int[] big = new int[n];
        for (int i = 0; i < n; i++) big[i] = 1 + rnd.nextInt(10000);
        long t = System.nanoTime();
        int b1 = maxAreaBrute(big);
        System.out.printf("Brute force:  %8d ms   best %d%n", (System.nanoTime() - t) / 1_000_000, b1);
        t = System.nanoTime();
        int b2 = maxArea(big);
        System.out.printf("Two pointers: %8.2f ms   best %d%n", (System.nanoTime() - t) / 1e6, b2);
        check("same answer", b1 == b2);
        System.out.println("(Times depend on your machine.)");
    }
}
