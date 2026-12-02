// DSA: Zero to Interview · Ep 2 · Space complexity + best, average, worst case
// The DotNet Office · https://www.youtube.com/@TheDotNetOffice
import java.util.Arrays;

public class Main {
    // O(n) time, O(1) extra space
    static long sum(int[] nums) {
        long total = 0;
        for (int i = 0; i < nums.length; i++)
            total += nums[i];
        return total;
    }

    // O(n) time, O(n) extra space: new int[n]
    static int[] reverseCopy(int[] nums) {
        int n = nums.length;
        int[] result = new int[n];
        for (int i = 0; i < n; i++)
            result[i] = nums[n - 1 - i];
        return result;
    }

    // O(n) time, O(1) extra space: two pointers
    static void reverseInPlace(int[] nums) {
        int left = 0, right = nums.length - 1;
        while (left < right) {
            int temp = nums[left];
            nums[left] = nums[right];
            nums[right] = temp;
            left++; right--;
        }
    }

    // O(n) time, O(n) extra space: n frames on the call stack
    static long sumRec(int[] nums, int n) {
        if (n == 0) return 0;
        return nums[n - 1] + sumRec(nums, n - 1);
    }

    // Best O(1), worst O(n), average ~n/2 -> O(n). steps[0] receives the step count.
    static int linearSearch(int[] nums, int target, int[] steps) {
        steps[0] = 0;
        for (int i = 0; i < nums.length; i++) {
            steps[0]++;
            if (nums[i] == target) return i;
        }
        return -1;
    }

    static long usedMB() {
        Runtime r = Runtime.getRuntime();
        System.gc();
        return (r.totalMemory() - r.freeMemory()) / 1_000_000;
    }

    public static void main(String[] args) {
        int[] nums = {4, 8, 15, 16, 23, 42};
        System.out.println("sum            = " + sum(nums));
        System.out.println("sumRec         = " + sumRec(nums, nums.length));
        System.out.println("reverseCopy    = " + Arrays.toString(reverseCopy(nums)));
        reverseInPlace(nums);
        System.out.println("reverseInPlace = " + Arrays.toString(nums));

        int[] big = new int[10_000_000];
        long a = usedMB();
        int[] copy = reverseCopy(big);
        long b = usedMB();
        reverseInPlace(big);
        long c = usedMB();
        System.out.println();
        System.out.println("reverseCopy    extra memory: about +" + (b - a) + " MB   O(n) space");
        System.out.println("reverseInPlace extra memory: about +" + (c - b) + " MB   O(1) space");
        if (copy.length == 0) System.out.println();

        System.out.println();
        int[] data = new int[1000];
        for (int i = 0; i < 1000; i++) data[i] = i + 1;
        int[] steps = new int[1];
        for (int target : new int[]{1, 500, 5000}) {
            linearSearch(data, target, steps);
            System.out.printf("target %4d: %4d steps%n", target, steps[0]);
        }

        System.out.println();
        try {
            sumRec(new int[1_000_000], 1_000_000);
        } catch (StackOverflowError e) {
            System.out.println("sumRec on 1,000,000 numbers -> StackOverflowError (the call stack is O(n) space)");
        }
    }
}
