/*
 * DSA: Zero to Interview - Ep 1: What is DSA + Big-O time complexity
 * The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
 *
 * Run:  javac Main.java && java Main
 */
import java.util.HashSet;
import java.util.Random;

public class Main {

    static long steps = 0;

    // O(1): one step, whatever the size of the array
    static int getFirst(int[] nums) {
        steps++;
        return nums[0];
    }

    // O(n): one pass over the array
    static int findMax(int[] nums) {
        int max = nums[0];
        for (int i = 0; i < nums.length; i++) {
            steps++;
            if (nums[i] > max) max = nums[i];
        }
        return max;
    }

    // O(n^2): a loop inside a loop compares every pair
    static boolean hasDuplicateSlow(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            for (int j = 0; j < nums.length; j++) {
                steps++;
                if (i != j && nums[i] == nums[j]) return true;
            }
        }
        return false;
    }

    // O(log n): binary search halves the range every guess
    static int guessNumber(int secret, int low, int high) {
        int guesses = 0;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            guesses++;
            if (mid == secret) return guesses;
            if (mid < secret) low = mid + 1;
            else high = mid - 1;
        }
        return -1;
    }

    // O(n): one loop, and each HashSet check is O(1) on average
    static boolean hasDuplicateFast(int[] nums) {
        HashSet<Integer> seen = new HashSet<>();
        for (int x : nums) {
            steps++;
            if (!seen.add(x)) return true; // add() is false if x was already there
        }
        return false;
    }

    static int[] uniqueNumbers(int n) {
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = i;
        Random rng = new Random(42);
        for (int i = n - 1; i > 0; i--) { int j = rng.nextInt(i + 1); int t = a[i]; a[i] = a[j]; a[j] = t; }
        return a;
    }

    public static void main(String[] args) {
        int[] small = {7, 3, 9, 4, 6};

        steps = 0;
        System.out.println("GetFirst  = " + getFirst(small) + "   steps = " + steps + "   -> O(1)");
        steps = 0;
        System.out.println("FindMax   = " + findMax(small) + "   steps = " + steps + "   -> O(n)");
        steps = 0;
        System.out.println("Duplicate = " + hasDuplicateSlow(new int[]{7, 3, 9, 4}) + "   steps = " + steps + "  -> O(n^2)");
        System.out.println("Guess 63 in 1..100 took " + guessNumber(63, 1, 100) + " guesses   -> O(log n)");

        int n = 100_000;
        int[] big = uniqueNumbers(n);
        System.out.printf("%nTiming with %,d numbers (no duplicates, so the worst case):%n", n);

        steps = 0;
        long t = System.nanoTime();
        boolean fast = hasDuplicateFast(big);
        double fastMs = (System.nanoTime() - t) / 1e6;
        System.out.printf("  HashSet    O(n)   : %-5b %,15d steps %10.1f ms%n", fast, steps, fastMs);

        steps = 0;
        t = System.nanoTime();
        boolean slow = hasDuplicateSlow(big);
        double slowMs = (System.nanoTime() - t) / 1e6;
        System.out.printf("  Nested     O(n^2) : %-5b %,15d steps %10.1f ms%n", slow, steps, slowMs);
        System.out.printf("  Same answer, about %,.0fx slower%n", slowMs / Math.max(fastMs, 0.001));
    }
}
