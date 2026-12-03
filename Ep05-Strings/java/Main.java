// DSA: Zero to Interview - Ep 5: Strings, from basics to interview problems
// The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
//
// Run:  javac Main.java && java Main   (Java 11+)

import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;

public class Main {

    // ---------------- Pattern 1: frequency counting ----------------
    // Lowercase letters only: int[26], index = c - 'a'. O(n) time, O(1) space.
    static int[] countLetters(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        return count;
    }

    // Any characters: a HashMap<Character, Integer>.
    static Map<Character, Integer> countChars(String s) {
        Map<Character, Integer> count = new HashMap<>();
        for (char c : s.toCharArray()) count.merge(c, 1, Integer::sum);
        return count;
    }

    // LeetCode 387: index of the first character that appears once, or -1.
    static int firstUniqChar(String s) {
        int[] count = countLetters(s);
        for (int i = 0; i < s.length(); i++)
            if (count[s.charAt(i) - 'a'] == 1) return i;
        return -1;
    }

    // ---------------- Pattern 2: anagrams ----------------
    // LeetCode 242: +1 for s, -1 for t, every count must end at zero.
    static boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            count[s.charAt(i) - 'a']++;
            count[t.charAt(i) - 'a']--;
        }
        for (int c : count)
            if (c != 0) return false;
        return true;
    }

    // ---------------- Pattern 3: palindromes with two pointers ----------------
    // LeetCode 125: skip non letters/digits, compare in lower case.
    static boolean isPalindrome(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            if (!Character.isLetterOrDigit(s.charAt(left))) { left++; continue; }
            if (!Character.isLetterOrDigit(s.charAt(right))) { right--; continue; }
            if (Character.toLowerCase(s.charAt(left)) != Character.toLowerCase(s.charAt(right)))
                return false;
            left++; right--;
        }
        return true;
    }

    // ---------------- Pattern 4: reversing ----------------
    // Strings are immutable in Java too: reverse a char[] with two pointers.
    static String reverseString(String s) {
        char[] a = s.toCharArray();
        reverse(a, 0, a.length - 1);
        return new String(a);
    }

    static void reverse(char[] a, int left, int right) {
        while (left < right) {
            char tmp = a[left]; a[left] = a[right]; a[right] = tmp;
            left++; right--;
        }
    }

    // LeetCode 151: split on spaces, drop empty words, reverse, join.
    static String reverseWords(String s) {
        List<String> words = Arrays.asList(s.trim().split("\\s+"));
        Collections.reverse(words);
        return String.join(" ", words);
    }

    // Without split: reverse the whole char[], then each word back.
    static String reverseWordsNoSplit(String s) {
        char[] a = s.trim().toCharArray();
        reverse(a, 0, a.length - 1);
        int start = 0;
        for (int i = 0; i <= a.length; i++) {
            if (i == a.length || a[i] == ' ') {
                reverse(a, start, i - 1);
                start = i + 1;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (char c : a)
            if (c != ' ' || (sb.length() > 0 && sb.charAt(sb.length() - 1) != ' ')) sb.append(c);
        return sb.toString();
    }

    // ---------------- checks + demos ----------------
    static void check(String name, Object got, Object want) {
        System.out.println((Objects.equals(got, want) ? "PASS" : "FAIL") + "  " + name + " = " + got);
    }

    public static void main(String[] args) {
        System.out.println("== Immutability + common methods ==");
        String s = "  Hello, World  ";
        System.out.println(s.length());                         // 16
        System.out.println(s.trim().toUpperCase());             // HELLO, WORLD
        String t = s.trim();
        System.out.println(t.substring(0, 5));                  // Hello  (Java: begin, end)
        System.out.println(t.indexOf("World"));                 // 7
        System.out.println(t.contains("C#"));                   // false
        System.out.println(String.join(" | ", t.split(", ")));  // Hello | World
        System.out.println("abc".equalsIgnoreCase("ABC"));      // true
        char[] chars = "hello".toCharArray(); chars[0] = 'j';   // String has no setter: it is immutable
        check("new String(chars)", new String(chars), "jello");

        System.out.println("\n== Patterns ==");
        int[] cnt = countLetters("banana");
        check("banana a,b,n", cnt[0] + "," + cnt[1] + "," + cnt['n' - 'a'], "3,1,2");
        check("countChars(\"a-a!\").get('a')", countChars("a-a!").get('a'), 2);
        check("firstUniqChar(\"leetcode\")", firstUniqChar("leetcode"), 0);
        check("firstUniqChar(\"loveleetcode\")", firstUniqChar("loveleetcode"), 2);
        check("firstUniqChar(\"aabb\")", firstUniqChar("aabb"), -1);
        check("isAnagram(\"listen\", \"silent\")", isAnagram("listen", "silent"), true);
        check("isAnagram(\"rat\", \"car\")", isAnagram("rat", "car"), false);
        check("isPalindrome(\"A man, a plan, a canal: Panama\")", isPalindrome("A man, a plan, a canal: Panama"), true);
        check("isPalindrome(\"race a car\")", isPalindrome("race a car"), false);
        check("reverseString(\"hello\")", reverseString("hello"), "olleh");
        check("reverseWords(\"  the sky is  blue \")", reverseWords("  the sky is  blue "), "blue is sky the");
        check("reverseWordsNoSplit(\"  the sky is  blue \")", reverseWordsNoSplit("  the sky is  blue "), "blue is sky the");

        System.out.println("\n== Timing: String + vs StringBuilder (100,000 appends) ==");
        final int N = 100_000;
        long t0 = System.nanoTime();
        String s1 = "";
        for (int i = 0; i < N; i++) s1 += "a";                   // copies the whole string every time: O(n²)
        long t1 = System.nanoTime();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < N; i++) sb.append('a');              // amortized O(1)
        String s2 = sb.toString();
        long t2 = System.nanoTime();
        System.out.printf("String +       %8.1f ms   length %d%n", (t1 - t0) / 1e6, s1.length());
        System.out.printf("StringBuilder  %8.1f ms   length %d%n", (t2 - t1) / 1e6, s2.length());
        System.out.println("(timings depend on your machine)");
    }
}
