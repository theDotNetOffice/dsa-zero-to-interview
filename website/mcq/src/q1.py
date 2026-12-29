from base import add

# ---------------- 1. Sliding window ----------------
add("Sliding window", "Easy", "What does this program print?", ["8", "9", "10", "11"], "9",
"It keeps a running sum of the last 3 numbers. The windows are 2+1+5=8, 1+5+1=7, 5+1+3=9 and 1+3+2=6, so the largest is 9. Each step adds one number and removes one, so it runs in O(n).",
cs=r'''using System;

int MaxSum(int[] a, int k) {
    int sum = 0, best = 0;
    for (int i = 0; i < a.Length; i++) {
        sum += a[i];
        if (i >= k) sum -= a[i - k];
        if (i >= k - 1) best = Math.Max(best, sum);
    }
    return best;
}
Console.WriteLine(MaxSum(new[] { 2, 1, 5, 1, 3, 2 }, 3));''',
java=r'''public class Main {
    static int maxSum(int[] a, int k) {
        int sum = 0, best = 0;
        for (int i = 0; i < a.length; i++) {
            sum += a[i];
            if (i >= k) sum -= a[i - k];
            if (i >= k - 1) best = Math.max(best, sum);
        }
        return best;
    }
    public static void main(String[] args) {
        System.out.println(maxSum(new int[]{2, 1, 5, 1, 3, 2}, 3));
    }
}''',
py=r'''def max_sum(a, k):
    s = best = 0
    for i, x in enumerate(a):
        s += x
        if i >= k:
            s -= a[i - k]
        if i >= k - 1:
            best = max(best, s)
    return best

print(max_sum([2, 1, 5, 1, 3, 2], 3))''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int maxSum(const vector<int>& a, int k) {
    int sum = 0, best = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        sum += a[i];
        if (i >= k) sum -= a[i - k];
        if (i >= k - 1) best = max(best, sum);
    }
    return best;
}
int main() {
    cout << maxSum({2, 1, 5, 1, 3, 2}, 3) << endl;
}''')

add("Sliding window", "Medium", "This finds the longest part of a string with no repeated letter. What does it print?", ["2", "3", "4", "6"], "3",
"The window grows to the right. When a letter repeats, the left edge jumps past its last position. For \"pwwkew\" the longest such part is \"wke\", which has 3 letters.",
cs=r'''using System;
using System.Collections.Generic;

int Longest(string s) {
    var last = new Dictionary<char, int>();
    int left = 0, best = 0;
    for (int right = 0; right < s.Length; right++) {
        if (last.TryGetValue(s[right], out int p) && p >= left) left = p + 1;
        last[s[right]] = right;
        best = Math.Max(best, right - left + 1);
    }
    return best;
}
Console.WriteLine(Longest("pwwkew"));''',
java=r'''import java.util.*;

public class Main {
    static int longest(String s) {
        Map<Character, Integer> last = new HashMap<>();
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            if (last.containsKey(c) && last.get(c) >= left) left = last.get(c) + 1;
            last.put(c, right);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
    public static void main(String[] args) {
        System.out.println(longest("pwwkew"));
    }
}''',
py=r'''def longest(s):
    last = {}
    left = best = 0
    for right, c in enumerate(s):
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = right
        best = max(best, right - left + 1)
    return best

print(longest("pwwkew"))''',
cpp=r'''#include <iostream>
#include <string>
#include <unordered_map>
#include <algorithm>
using namespace std;

int longest(const string& s) {
    unordered_map<char, int> last;
    int left = 0, best = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        auto it = last.find(s[right]);
        if (it != last.end() && it->second >= left) left = it->second + 1;
        last[s[right]] = right;
        best = max(best, right - left + 1);
    }
    return best;
}
int main() {
    cout << longest("pwwkew") << endl;
}''')

add("Sliding window", "Hard", "This finds the shortest part of the array whose sum is at least 7. What does it print?", ["1", "2", "3", "0"], "2",
"The window grows until the sum reaches 7, then shrinks from the left while the sum stays at 7 or more. The shortest part found is [4, 3], so it prints 2. Each number enters and leaves once, so this is O(n).",
cs=r'''using System;

int MinLen(int target, int[] a) {
    int left = 0, sum = 0, best = int.MaxValue;
    for (int right = 0; right < a.Length; right++) {
        sum += a[right];
        while (sum >= target) {
            best = Math.Min(best, right - left + 1);
            sum -= a[left++];
        }
    }
    return best == int.MaxValue ? 0 : best;
}
Console.WriteLine(MinLen(7, new[] { 2, 3, 1, 2, 4, 3 }));''',
java=r'''public class Main {
    static int minLen(int target, int[] a) {
        int left = 0, sum = 0, best = Integer.MAX_VALUE;
        for (int right = 0; right < a.length; right++) {
            sum += a[right];
            while (sum >= target) {
                best = Math.min(best, right - left + 1);
                sum -= a[left++];
            }
        }
        return best == Integer.MAX_VALUE ? 0 : best;
    }
    public static void main(String[] args) {
        System.out.println(minLen(7, new int[]{2, 3, 1, 2, 4, 3}));
    }
}''',
py=r'''def min_len(target, a):
    left = s = 0
    best = float("inf")
    for right, x in enumerate(a):
        s += x
        while s >= target:
            best = min(best, right - left + 1)
            s -= a[left]
            left += 1
    return 0 if best == float("inf") else best

print(min_len(7, [2, 3, 1, 2, 4, 3]))''',
cpp=r'''#include <iostream>
#include <vector>
#include <climits>
#include <algorithm>
using namespace std;

int minLen(int target, const vector<int>& a) {
    int left = 0, sum = 0, best = INT_MAX;
    for (int right = 0; right < (int)a.size(); right++) {
        sum += a[right];
        while (sum >= target) {
            best = min(best, right - left + 1);
            sum -= a[left++];
        }
    }
    return best == INT_MAX ? 0 : best;
}
int main() {
    cout << minLen(7, {2, 3, 1, 2, 4, 3}) << endl;
}''')

# ---------------- 2. Two pointers ----------------
add("Two pointers", "Easy", "The array is sorted. This looks for two numbers that add up to 8. What does it print?", ["1 3", "0 4", "2 3", "-1 -1"], "1 3",
"One pointer starts at each end. If the sum is too small, move the left pointer right; if too big, move the right pointer left. 2 + 6 = 8, which are at positions 1 and 3.",
cs=r'''using System;

(int, int) PairSum(int[] a, int target) {
    int i = 0, j = a.Length - 1;
    while (i < j) {
        int s = a[i] + a[j];
        if (s == target) return (i, j);
        if (s < target) i++; else j--;
    }
    return (-1, -1);
}
var (x, y) = PairSum(new[] { 1, 2, 4, 6, 10 }, 8);
Console.WriteLine($"{x} {y}");''',
java=r'''public class Main {
    static int[] pairSum(int[] a, int target) {
        int i = 0, j = a.length - 1;
        while (i < j) {
            int s = a[i] + a[j];
            if (s == target) return new int[]{i, j};
            if (s < target) i++; else j--;
        }
        return new int[]{-1, -1};
    }
    public static void main(String[] args) {
        int[] r = pairSum(new int[]{1, 2, 4, 6, 10}, 8);
        System.out.println(r[0] + " " + r[1]);
    }
}''',
py=r'''def pair_sum(a, target):
    i, j = 0, len(a) - 1
    while i < j:
        s = a[i] + a[j]
        if s == target:
            return i, j
        if s < target:
            i += 1
        else:
            j -= 1
    return -1, -1

x, y = pair_sum([1, 2, 4, 6, 10], 8)
print(x, y)''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

pair<int, int> pairSum(const vector<int>& a, int target) {
    int i = 0, j = (int)a.size() - 1;
    while (i < j) {
        int s = a[i] + a[j];
        if (s == target) return {i, j};
        if (s < target) i++; else j--;
    }
    return {-1, -1};
}
int main() {
    auto [x, y] = pairSum({1, 2, 4, 6, 10}, 8);
    cout << x << " " << y << endl;
}''')

add("Two pointers", "Medium", "This removes repeats from a sorted array in place. What does it print?", ["4", "5", "6", "10"], "5",
"The slow pointer marks the end of the unique part. The fast pointer copies a value only when it differs from the last unique one. The unique values are 0, 1, 2, 3, 4, so the new length is 5.",
cs=r'''using System;

int Dedupe(int[] a) {
    int slow = 0;
    for (int fast = 1; fast < a.Length; fast++)
        if (a[fast] != a[slow]) a[++slow] = a[fast];
    return slow + 1;
}
Console.WriteLine(Dedupe(new[] { 0, 0, 1, 1, 1, 2, 2, 3, 3, 4 }));''',
java=r'''public class Main {
    static int dedupe(int[] a) {
        int slow = 0;
        for (int fast = 1; fast < a.length; fast++)
            if (a[fast] != a[slow]) a[++slow] = a[fast];
        return slow + 1;
    }
    public static void main(String[] args) {
        System.out.println(dedupe(new int[]{0, 0, 1, 1, 1, 2, 2, 3, 3, 4}));
    }
}''',
py=r'''def dedupe(a):
    slow = 0
    for fast in range(1, len(a)):
        if a[fast] != a[slow]:
            slow += 1
            a[slow] = a[fast]
    return slow + 1

print(dedupe([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

int dedupe(vector<int>& a) {
    int slow = 0;
    for (int fast = 1; fast < (int)a.size(); fast++)
        if (a[fast] != a[slow]) a[++slow] = a[fast];
    return slow + 1;
}
int main() {
    vector<int> a = {0, 0, 1, 1, 1, 2, 2, 3, 3, 4};
    cout << dedupe(a) << endl;
}''')

add("Two pointers", "Hard", "This works out how much rain water is trapped between the bars. What does it print?", ["5", "6", "7", "8"], "6",
"Water above a bar depends on the shorter of the tallest bars on its left and right. The side with the smaller maximum is already decided, so that pointer moves in. The total for this classic input is 6, found in O(n) time and O(1) extra space.",
cs=r'''using System;

int Trap(int[] h) {
    int l = 0, r = h.Length - 1, leftMax = 0, rightMax = 0, water = 0;
    while (l < r) {
        if (h[l] < h[r]) {
            leftMax = Math.Max(leftMax, h[l]);
            water += leftMax - h[l++];
        } else {
            rightMax = Math.Max(rightMax, h[r]);
            water += rightMax - h[r--];
        }
    }
    return water;
}
Console.WriteLine(Trap(new[] { 0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1 }));''',
java=r'''public class Main {
    static int trap(int[] h) {
        int l = 0, r = h.length - 1, leftMax = 0, rightMax = 0, water = 0;
        while (l < r) {
            if (h[l] < h[r]) {
                leftMax = Math.max(leftMax, h[l]);
                water += leftMax - h[l++];
            } else {
                rightMax = Math.max(rightMax, h[r]);
                water += rightMax - h[r--];
            }
        }
        return water;
    }
    public static void main(String[] args) {
        System.out.println(trap(new int[]{0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}));
    }
}''',
py=r'''def trap(h):
    l, r = 0, len(h) - 1
    left_max = right_max = water = 0
    while l < r:
        if h[l] < h[r]:
            left_max = max(left_max, h[l])
            water += left_max - h[l]
            l += 1
        else:
            right_max = max(right_max, h[r])
            water += right_max - h[r]
            r -= 1
    return water

print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int trap(const vector<int>& h) {
    int l = 0, r = (int)h.size() - 1, leftMax = 0, rightMax = 0, water = 0;
    while (l < r) {
        if (h[l] < h[r]) {
            leftMax = max(leftMax, h[l]);
            water += leftMax - h[l++];
        } else {
            rightMax = max(rightMax, h[r]);
            water += rightMax - h[r--];
        }
    }
    return water;
}
int main() {
    cout << trap({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) << endl;
}''')

# ---------------- 3. Binary search ----------------
add("Binary search", "Easy", "What does this binary search print?", ["2", "3", "4", "-1"], "3",
"First check: lo=0, hi=5, mid=2, and a[2]=5 is less than 7, so lo becomes 3. Next mid=4, and a[4]=9 is greater than 7, so hi becomes 3. Then mid=3 and a[3]=7, so it returns 3.",
cs=r'''using System;

int Search(int[] a, int x) {
    int lo = 0, hi = a.Length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == x) return mid;
        if (a[mid] < x) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}
Console.WriteLine(Search(new[] { 1, 3, 5, 7, 9, 11 }, 7));''',
java=r'''public class Main {
    static int search(int[] a, int x) {
        int lo = 0, hi = a.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (a[mid] == x) return mid;
            if (a[mid] < x) lo = mid + 1; else hi = mid - 1;
        }
        return -1;
    }
    public static void main(String[] args) {
        System.out.println(search(new int[]{1, 3, 5, 7, 9, 11}, 7));
    }
}''',
py=r'''def search(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(search([1, 3, 5, 7, 9, 11], 7))''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

int search(const vector<int>& a, int x) {
    int lo = 0, hi = (int)a.size() - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] == x) return mid;
        if (a[mid] < x) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}
int main() {
    cout << search({1, 3, 5, 7, 9, 11}, 7) << endl;
}''')

add("Binary search", "Medium", "This version does not stop when it finds the value. What does it print?", ["1", "2", "3", "-1"], "1",
"When a[mid] equals x it saves mid and keeps searching to the left (hi = mid - 1). So it returns the first position of 2, which is 1. This is the usual way to find the first or last copy of a value.",
cs=r'''using System;

int First(int[] a, int x) {
    int lo = 0, hi = a.Length - 1, ans = -1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] >= x) {
            if (a[mid] == x) ans = mid;
            hi = mid - 1;
        } else lo = mid + 1;
    }
    return ans;
}
Console.WriteLine(First(new[] { 1, 2, 2, 2, 3, 5 }, 2));''',
java=r'''public class Main {
    static int first(int[] a, int x) {
        int lo = 0, hi = a.length - 1, ans = -1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (a[mid] >= x) {
                if (a[mid] == x) ans = mid;
                hi = mid - 1;
            } else lo = mid + 1;
        }
        return ans;
    }
    public static void main(String[] args) {
        System.out.println(first(new int[]{1, 2, 2, 2, 3, 5}, 2));
    }
}''',
py=r'''def first(a, x):
    lo, hi, ans = 0, len(a) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] >= x:
            if a[mid] == x:
                ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans

print(first([1, 2, 2, 2, 3, 5], 2))''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

int first(const vector<int>& a, int x) {
    int lo = 0, hi = (int)a.size() - 1, ans = -1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (a[mid] >= x) {
            if (a[mid] == x) ans = mid;
            hi = mid - 1;
        } else lo = mid + 1;
    }
    return ans;
}
int main() {
    cout << first({1, 2, 2, 2, 3, 5}, 2) << endl;
}''')

add("Binary search", "Hard", "Koko eats bananas at speed k per hour and must finish all piles in 8 hours. This searches for the smallest k. What does it print?", ["3", "4", "6", "11"], "4",
"This is binary search on the answer. For a speed k, the hours needed are the sum of ceil(pile / k). At k=4 that is 1+2+2+3 = 8, which fits. At k=3 it is 1+2+3+4 = 10, which is too slow. So the answer is 4.",
cs=r'''using System;

int MinSpeed(int[] piles, int h) {
    int lo = 1, hi = 0;
    foreach (int p in piles) hi = Math.Max(hi, p);
    while (lo < hi) {
        int k = lo + (hi - lo) / 2, hours = 0;
        foreach (int p in piles) hours += (p + k - 1) / k;
        if (hours <= h) hi = k; else lo = k + 1;
    }
    return lo;
}
Console.WriteLine(MinSpeed(new[] { 3, 6, 7, 11 }, 8));''',
java=r'''public class Main {
    static int minSpeed(int[] piles, int h) {
        int lo = 1, hi = 0;
        for (int p : piles) hi = Math.max(hi, p);
        while (lo < hi) {
            int k = lo + (hi - lo) / 2, hours = 0;
            for (int p : piles) hours += (p + k - 1) / k;
            if (hours <= h) hi = k; else lo = k + 1;
        }
        return lo;
    }
    public static void main(String[] args) {
        System.out.println(minSpeed(new int[]{3, 6, 7, 11}, 8));
    }
}''',
py=r'''def min_speed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        k = (lo + hi) // 2
        hours = sum((p + k - 1) // k for p in piles)
        if hours <= h:
            hi = k
        else:
            lo = k + 1
    return lo

print(min_speed([3, 6, 7, 11], 8))''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int minSpeed(const vector<int>& piles, int h) {
    int lo = 1, hi = *max_element(piles.begin(), piles.end());
    while (lo < hi) {
        int k = lo + (hi - lo) / 2, hours = 0;
        for (int p : piles) hours += (p + k - 1) / k;
        if (hours <= h) hi = k; else lo = k + 1;
    }
    return lo;
}
int main() {
    cout << minSpeed({3, 6, 7, 11}, 8) << endl;
}''')

# ---------------- 4. Prefix sum ----------------
add("Prefix sum", "Easy", "What does this program print?", ["10", "11", "14", "15"], "11",
"pre[i] holds the sum of the first i numbers, so the sum from index l to r is pre[r+1] - pre[l]. Here that is a[1..4] = 1 + 4 + 1 + 5 = 11. Each range sum takes O(1) after O(n) setup.",
cs=r'''using System;

int[] a = { 3, 1, 4, 1, 5, 9 };
int[] pre = new int[a.Length + 1];
for (int i = 0; i < a.Length; i++) pre[i + 1] = pre[i] + a[i];

int l = 1, r = 4;
Console.WriteLine(pre[r + 1] - pre[l]);''',
java=r'''public class Main {
    public static void main(String[] args) {
        int[] a = {3, 1, 4, 1, 5, 9};
        int[] pre = new int[a.length + 1];
        for (int i = 0; i < a.length; i++) pre[i + 1] = pre[i] + a[i];

        int l = 1, r = 4;
        System.out.println(pre[r + 1] - pre[l]);
    }
}''',
py=r'''a = [3, 1, 4, 1, 5, 9]
pre = [0] * (len(a) + 1)
for i, x in enumerate(a):
    pre[i + 1] = pre[i] + x

l, r = 1, 4
print(pre[r + 1] - pre[l])''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> a = {3, 1, 4, 1, 5, 9};
    vector<int> pre(a.size() + 1, 0);
    for (size_t i = 0; i < a.size(); i++) pre[i + 1] = pre[i] + a[i];

    int l = 1, r = 4;
    cout << pre[r + 1] - pre[l] << endl;
}''')

add("Prefix sum", "Medium", "This counts the subarrays whose sum is exactly 3. What does it print?", ["2", "3", "4", "5"], "4",
"The running sums are 0, 1, 3, 4, 6, 7. A subarray sums to 3 when two running sums differ by 3. The map counts earlier sums, giving 4 matches: [1,2], [2,1], [1,2] and [2,1]. This works with negative numbers too, unlike a sliding window.",
cs=r'''using System;
using System.Collections.Generic;

int Count(int[] a, int k) {
    var seen = new Dictionary<int, int> { [0] = 1 };
    int sum = 0, count = 0;
    foreach (int x in a) {
        sum += x;
        if (seen.TryGetValue(sum - k, out int c)) count += c;
        seen[sum] = seen.GetValueOrDefault(sum) + 1;
    }
    return count;
}
Console.WriteLine(Count(new[] { 1, 2, 1, 2, 1 }, 3));''',
java=r'''import java.util.*;

public class Main {
    static int count(int[] a, int k) {
        Map<Integer, Integer> seen = new HashMap<>();
        seen.put(0, 1);
        int sum = 0, count = 0;
        for (int x : a) {
            sum += x;
            count += seen.getOrDefault(sum - k, 0);
            seen.merge(sum, 1, Integer::sum);
        }
        return count;
    }
    public static void main(String[] args) {
        System.out.println(count(new int[]{1, 2, 1, 2, 1}, 3));
    }
}''',
py=r'''def count(a, k):
    seen = {0: 1}
    s = total = 0
    for x in a:
        s += x
        total += seen.get(s - k, 0)
        seen[s] = seen.get(s, 0) + 1
    return total

print(count([1, 2, 1, 2, 1], 3))''',
cpp=r'''#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

int countK(const vector<int>& a, int k) {
    unordered_map<int, int> seen{{0, 1}};
    int sum = 0, count = 0;
    for (int x : a) {
        sum += x;
        if (seen.count(sum - k)) count += seen[sum - k];
        seen[sum]++;
    }
    return count;
}
int main() {
    cout << countK({1, 2, 1, 2, 1}, 3) << endl;
}''')

add("Prefix sum", "Hard", "This finds the index where the sum on the left equals the sum on the right. What does it print?", ["2", "3", "4", "-1"], "3",
"The total is 28. At index 3 the left sum is 1+7+3 = 11, and the right sum is 28 - 11 - 6 = 11. Using the total avoids building a second array, so it is O(n) time and O(1) space.",
cs=r'''using System;
using System.Linq;

int Pivot(int[] a) {
    int total = a.Sum(), left = 0;
    for (int i = 0; i < a.Length; i++) {
        if (left == total - left - a[i]) return i;
        left += a[i];
    }
    return -1;
}
Console.WriteLine(Pivot(new[] { 1, 7, 3, 6, 5, 6 }));''',
java=r'''import java.util.*;

public class Main {
    static int pivot(int[] a) {
        int total = Arrays.stream(a).sum(), left = 0;
        for (int i = 0; i < a.length; i++) {
            if (left == total - left - a[i]) return i;
            left += a[i];
        }
        return -1;
    }
    public static void main(String[] args) {
        System.out.println(pivot(new int[]{1, 7, 3, 6, 5, 6}));
    }
}''',
py=r'''def pivot(a):
    total, left = sum(a), 0
    for i, x in enumerate(a):
        if left == total - left - x:
            return i
        left += x
    return -1

print(pivot([1, 7, 3, 6, 5, 6]))''',
cpp=r'''#include <iostream>
#include <vector>
#include <numeric>
using namespace std;

int pivot(const vector<int>& a) {
    int total = accumulate(a.begin(), a.end(), 0), left = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        if (left == total - left - a[i]) return i;
        left += a[i];
    }
    return -1;
}
int main() {
    cout << pivot({1, 7, 3, 6, 5, 6}) << endl;
}''')
