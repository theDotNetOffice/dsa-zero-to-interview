# DSA: Zero to Interview - Ep 5: Strings, from basics to interview problems
# The DotNet Office  |  https://www.youtube.com/@TheDotNetOffice
#
# Run:  python main.py   (Python 3.8+)

import time


# ---------------- Pattern 1: frequency counting ----------------
def count_letters(s):
    """Lowercase letters only: list of 26 counters, index = ord(c) - ord('a'). O(n) time, O(1) space."""
    count = [0] * 26
    for c in s:
        count[ord(c) - ord('a')] += 1
    return count


def count_chars(s):
    """Any characters: a dict (like Dictionary<char, int> in C#)."""
    count = {}
    for c in s:
        count[c] = count.get(c, 0) + 1
    return count


def first_uniq_char(s):
    """LeetCode 387: index of the first character that appears once, or -1. Two passes, O(n)."""
    count = count_letters(s)
    for i, c in enumerate(s):
        if count[ord(c) - ord('a')] == 1:
            return i
    return -1


# ---------------- Pattern 2: anagrams ----------------
def is_anagram(s, t):
    """LeetCode 242: +1 for s, -1 for t, every count must end at zero. O(n) time, O(1) space."""
    if len(s) != len(t):
        return False
    count = [0] * 26
    for a, b in zip(s, t):
        count[ord(a) - ord('a')] += 1
        count[ord(b) - ord('a')] -= 1
    return all(c == 0 for c in count)


# ---------------- Pattern 3: palindromes with two pointers ----------------
def is_palindrome(s):
    """LeetCode 125: skip non letters/digits, compare in lower case. O(n) time, O(1) space."""
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


# ---------------- Pattern 4: reversing ----------------
def reverse_string(s):
    """Strings are immutable in Python too: reverse a list of chars with two pointers."""
    a = list(s)
    left, right = 0, len(a) - 1
    while left < right:
        a[left], a[right] = a[right], a[left]
        left += 1
        right -= 1
    return ''.join(a)


def reverse_words(s):
    """LeetCode 151: split() drops extra spaces, reverse, join. O(n) time, O(n) space."""
    return ' '.join(reversed(s.split()))


def _reverse(a, left, right):
    while left < right:
        a[left], a[right] = a[right], a[left]
        left += 1
        right -= 1


def reverse_words_no_split(s):
    """Reverse the whole char list, then reverse each word back."""
    a = list(s.strip())
    _reverse(a, 0, len(a) - 1)
    start = 0
    for i in range(len(a) + 1):
        if i == len(a) or a[i] == ' ':
            _reverse(a, start, i - 1)
            start = i + 1
    out = []
    for c in a:                       # collapse multiple spaces
        if c != ' ' or (out and out[-1] != ' '):
            out.append(c)
    return ''.join(out)


# ---------------- checks + demos ----------------
def check(name, got, want):
    print(f"{'PASS' if got == want else 'FAIL'}  {name} = {got!r}")


def main():
    print("== Immutability + common methods ==")
    s = "  Hello, World  "
    print(len(s))                                  # 16
    print(s.strip().upper())                       # HELLO, WORLD
    t = s.strip()
    print(t[0:5])                                  # Hello   (Substring(0, 5))
    print(t.find("World"))                         # 7       (IndexOf)
    print("C#" in t)                               # False   (Contains)
    print(" | ".join(t.split(", ")))               # Hello | World
    print("abc".casefold() == "ABC".casefold())    # True    (case-insensitive compare)
    # s[0] = 'j'   -> TypeError: 'str' object does not support item assignment (immutable)
    chars = list("hello"); chars[0] = 'j'
    check("''.join(chars)", ''.join(chars), "jello")

    print("\n== Patterns ==")
    cnt = count_letters("banana")
    check("banana a,b,n", (cnt[0], cnt[1], cnt[ord('n') - 97]), (3, 1, 2))
    check("count_chars('a-a!')['a']", count_chars("a-a!")['a'], 2)
    check("first_uniq_char('leetcode')", first_uniq_char("leetcode"), 0)
    check("first_uniq_char('loveleetcode')", first_uniq_char("loveleetcode"), 2)
    check("first_uniq_char('aabb')", first_uniq_char("aabb"), -1)
    check("is_anagram('listen', 'silent')", is_anagram("listen", "silent"), True)
    check("is_anagram('rat', 'car')", is_anagram("rat", "car"), False)
    check("is_palindrome('A man, a plan, a canal: Panama')", is_palindrome("A man, a plan, a canal: Panama"), True)
    check("is_palindrome('race a car')", is_palindrome("race a car"), False)
    check("reverse_string('hello')", reverse_string("hello"), "olleh")
    check("reverse_words('  the sky is  blue ')", reverse_words("  the sky is  blue "), "blue is sky the")
    check("reverse_words_no_split('  the sky is  blue ')", reverse_words_no_split("  the sky is  blue "), "blue is sky the")

    print("\n== Timing: += vs list + join (100,000 appends) ==")
    n = 100_000
    t0 = time.perf_counter()
    s1 = ""
    for _ in range(n):
        s1 = s1 + "a"          # CPython sometimes optimises this in place; in general it copies (O(n²))
    t1 = time.perf_counter()
    parts = []
    for _ in range(n):
        parts.append("a")      # Python's "StringBuilder": collect pieces, join once
    s2 = "".join(parts)
    t2 = time.perf_counter()
    print(f"string +       {(t1 - t0) * 1000:8.1f} ms   length {len(s1)}")
    print(f"list + join    {(t2 - t1) * 1000:8.1f} ms   length {len(s2)}")
    print("(timings depend on your machine)")


if __name__ == "__main__":
    main()
