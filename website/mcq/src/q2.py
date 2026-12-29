from base import add

# ---------------- 5. Fast and slow pointers ----------------
add("Fast and slow pointers", "Easy", "The list is 1 → 2 → 3 → 4 → 5 → 6. What does this program print?", ["3", "4", "3 and 4", "6"], "4",
"Slow moves one step and fast moves two. When fast reaches the end, slow is in the middle. With an even number of nodes this loop stops on the second middle node, which is 4.",
cs=r'''using System;

Node head = null;
for (int v = 6; v >= 1; v--) head = new Node(v, head);

Node slow = head, fast = head;
while (fast != null && fast.Next != null) {
    slow = slow.Next;
    fast = fast.Next.Next;
}
Console.WriteLine(slow.Val);

class Node {
    public int Val; public Node Next;
    public Node(int v, Node n) { Val = v; Next = n; }
}''',
java=r'''public class Main {
    static class Node {
        int val; Node next;
        Node(int v, Node n) { val = v; next = n; }
    }
    public static void main(String[] args) {
        Node head = null;
        for (int v = 6; v >= 1; v--) head = new Node(v, head);

        Node slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        System.out.println(slow.val);
    }
}''',
py=r'''class Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt

head = None
for v in range(6, 0, -1):
    head = Node(v, head)

slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
print(slow.val)''',
cpp=r'''#include <iostream>
using namespace std;

struct Node {
    int val; Node* next;
    Node(int v, Node* n) : val(v), next(n) {}
};
int main() {
    Node* head = nullptr;
    for (int v = 6; v >= 1; v--) head = new Node(v, head);

    Node *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    cout << slow->val << endl;
}''')

add("Fast and slow pointers", "Medium", "A number is \"happy\" if repeatedly replacing it by the sum of the squares of its digits reaches 1. What does this program print?", ["1", "0", "It never stops", "7"], "1",
"7 → 49 → 97 → 130 → 10 → 1, so 7 is happy and it prints 1. If a number is not happy the values loop forever, and the fast and slow pointers are guaranteed to meet inside that loop, so the program always stops.",
cs=r'''using System;

int Next(int n) {
    int s = 0;
    while (n > 0) { int d = n % 10; s += d * d; n /= 10; }
    return s;
}
int IsHappy(int n) {
    int slow = n, fast = Next(n);
    while (fast != 1 && slow != fast) {
        slow = Next(slow);
        fast = Next(Next(fast));
    }
    return fast == 1 ? 1 : 0;
}
Console.WriteLine(IsHappy(7));''',
java=r'''public class Main {
    static int next(int n) {
        int s = 0;
        while (n > 0) { int d = n % 10; s += d * d; n /= 10; }
        return s;
    }
    static int isHappy(int n) {
        int slow = n, fast = next(n);
        while (fast != 1 && slow != fast) {
            slow = next(slow);
            fast = next(next(fast));
        }
        return fast == 1 ? 1 : 0;
    }
    public static void main(String[] args) {
        System.out.println(isHappy(7));
    }
}''',
py=r'''def nxt(n):
    s = 0
    while n > 0:
        d = n % 10
        s += d * d
        n //= 10
    return s

def is_happy(n):
    slow, fast = n, nxt(n)
    while fast != 1 and slow != fast:
        slow = nxt(slow)
        fast = nxt(nxt(fast))
    return 1 if fast == 1 else 0

print(is_happy(7))''',
cpp=r'''#include <iostream>
using namespace std;

int nextNum(int n) {
    int s = 0;
    while (n > 0) { int d = n % 10; s += d * d; n /= 10; }
    return s;
}
int isHappy(int n) {
    int slow = n, fast = nextNum(n);
    while (fast != 1 && slow != fast) {
        slow = nextNum(slow);
        fast = nextNum(nextNum(fast));
    }
    return fast == 1 ? 1 : 0;
}
int main() {
    cout << isHappy(7) << endl;
}''')

add("Fast and slow pointers", "Hard", "The array holds n+1 numbers from 1 to n, so one number repeats. This treats each value as a pointer to the next index. What does it print?", ["1", "2", "3", "4"], "3",
"Following index → value makes a linked list with a cycle, and the repeated number is where the cycle starts. Phase 1 finds a meeting point. In phase 2, one pointer restarts from the beginning; both then move one step at a time and meet at the cycle start, 3. This uses O(1) extra space and does not change the array.",
cs=r'''using System;

int FindDuplicate(int[] a) {
    int slow = a[0], fast = a[0];
    do { slow = a[slow]; fast = a[a[fast]]; } while (slow != fast);
    slow = a[0];
    while (slow != fast) { slow = a[slow]; fast = a[fast]; }
    return slow;
}
Console.WriteLine(FindDuplicate(new[] { 3, 1, 3, 4, 2 }));''',
java=r'''public class Main {
    static int findDuplicate(int[] a) {
        int slow = a[0], fast = a[0];
        do { slow = a[slow]; fast = a[a[fast]]; } while (slow != fast);
        slow = a[0];
        while (slow != fast) { slow = a[slow]; fast = a[fast]; }
        return slow;
    }
    public static void main(String[] args) {
        System.out.println(findDuplicate(new int[]{3, 1, 3, 4, 2}));
    }
}''',
py=r'''def find_duplicate(a):
    slow = fast = a[0]
    while True:
        slow = a[slow]
        fast = a[a[fast]]
        if slow == fast:
            break
    slow = a[0]
    while slow != fast:
        slow = a[slow]
        fast = a[fast]
    return slow

print(find_duplicate([3, 1, 3, 4, 2]))''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

int findDuplicate(const vector<int>& a) {
    int slow = a[0], fast = a[0];
    do { slow = a[slow]; fast = a[a[fast]]; } while (slow != fast);
    slow = a[0];
    while (slow != fast) { slow = a[slow]; fast = a[fast]; }
    return slow;
}
int main() {
    cout << findDuplicate({3, 1, 3, 4, 2}) << endl;
}''')

# ---------------- 6. Hash map ----------------
add("Hash map", "Easy", "This is the classic Two Sum. What does it print?", ["0 0", "0 1", "1 2", "0 2"], "1 2",
"For each number it checks whether target - number was seen before, and only then stores the current number. That order stops it from pairing 3 with itself (0 0). 2 + 4 = 6, at positions 1 and 2.",
cs=r'''using System;
using System.Collections.Generic;

int[] a = { 3, 2, 4 };
int target = 6;
var seen = new Dictionary<int, int>();
for (int i = 0; i < a.Length; i++) {
    if (seen.TryGetValue(target - a[i], out int j)) {
        Console.WriteLine($"{j} {i}");
        break;
    }
    seen[a[i]] = i;
}''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {3, 2, 4};
        int target = 6;
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < a.length; i++) {
            if (seen.containsKey(target - a[i])) {
                System.out.println(seen.get(target - a[i]) + " " + i);
                break;
            }
            seen.put(a[i], i);
        }
    }
}''',
py=r'''a = [3, 2, 4]
target = 6
seen = {}
for i, x in enumerate(a):
    if target - x in seen:
        print(seen[target - x], i)
        break
    seen[x] = i''',
cpp=r'''#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

int main() {
    vector<int> a = {3, 2, 4};
    int target = 6;
    unordered_map<int, int> seen;
    for (int i = 0; i < (int)a.size(); i++) {
        auto it = seen.find(target - a[i]);
        if (it != seen.end()) {
            cout << it->second << " " << i << endl;
            break;
        }
        seen[a[i]] = i;
    }
}''')

add("Hash map", "Medium", "This groups words that are anagrams of each other. How many groups does it print?", ["2", "3", "4", "6"], "3",
"Each word is sorted to make a key, so \"eat\", \"tea\" and \"ate\" all become \"aet\". The keys are aet, ant and abt, so there are 3 groups. Time is O(n · k log k) for n words of length k.",
cs=r'''using System;
using System.Collections.Generic;

string[] words = { "eat", "tea", "tan", "ate", "nat", "bat" };
var groups = new Dictionary<string, List<string>>();
foreach (var w in words) {
    char[] c = w.ToCharArray();
    Array.Sort(c);
    string key = new string(c);
    if (!groups.ContainsKey(key)) groups[key] = new List<string>();
    groups[key].Add(w);
}
Console.WriteLine(groups.Count);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        String[] words = {"eat", "tea", "tan", "ate", "nat", "bat"};
        Map<String, List<String>> groups = new HashMap<>();
        for (String w : words) {
            char[] c = w.toCharArray();
            Arrays.sort(c);
            String key = new String(c);
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(w);
        }
        System.out.println(groups.size());
    }
}''',
py=r'''words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
for w in words:
    key = "".join(sorted(w))
    groups.setdefault(key, []).append(w)
print(len(groups))''',
cpp=r'''#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>
using namespace std;

int main() {
    vector<string> words = {"eat", "tea", "tan", "ate", "nat", "bat"};
    unordered_map<string, vector<string>> groups;
    for (const string& w : words) {
        string key = w;
        sort(key.begin(), key.end());
        groups[key].push_back(w);
    }
    cout << groups.size() << endl;
}''')

add("Hash map", "Hard", "This finds the longest run of consecutive numbers in O(n). What does it print?", ["3", "4", "5", "6"], "4",
"All numbers go into a set. A run is only counted from its first number (one where x - 1 is not in the set), so each number is visited a small, fixed number of times. The run 1, 2, 3, 4 has length 4.",
cs=r'''using System;
using System.Collections.Generic;

int[] a = { 100, 4, 200, 1, 3, 2 };
var set = new HashSet<int>(a);
int best = 0;
foreach (int x in set) {
    if (set.Contains(x - 1)) continue;
    int len = 1;
    while (set.Contains(x + len)) len++;
    best = Math.Max(best, len);
}
Console.WriteLine(best);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {100, 4, 200, 1, 3, 2};
        Set<Integer> set = new HashSet<>();
        for (int x : a) set.add(x);
        int best = 0;
        for (int x : set) {
            if (set.contains(x - 1)) continue;
            int len = 1;
            while (set.contains(x + len)) len++;
            best = Math.max(best, len);
        }
        System.out.println(best);
    }
}''',
py=r'''a = [100, 4, 200, 1, 3, 2]
s = set(a)
best = 0
for x in s:
    if x - 1 in s:
        continue
    length = 1
    while x + length in s:
        length += 1
    best = max(best, length)
print(best)''',
cpp=r'''#include <iostream>
#include <vector>
#include <unordered_set>
#include <algorithm>
using namespace std;

int main() {
    vector<int> a = {100, 4, 200, 1, 3, 2};
    unordered_set<int> s(a.begin(), a.end());
    int best = 0;
    for (int x : s) {
        if (s.count(x - 1)) continue;
        int len = 1;
        while (s.count(x + len)) len++;
        best = max(best, len);
    }
    cout << best << endl;
}''')

# ---------------- 7. Stack ----------------
add("Stack", "Easy", "This checks brackets with a stack and counts how many strings are valid. What does it print?", ["0", "1", "2", "3"], "2",
"An opening bracket is pushed; a closing bracket must match the top of the stack. \"()[]{}\" and \"{[]}\" are valid. \"(]\" fails because ] does not match (. So 2 are valid.",
cs=r'''using System;
using System.Collections.Generic;

bool Valid(string s) {
    var st = new Stack<char>();
    foreach (char c in s) {
        if (c == '(' || c == '[' || c == '{') { st.Push(c); continue; }
        char open = c == ')' ? '(' : c == ']' ? '[' : '{';
        if (st.Count == 0 || st.Pop() != open) return false;
    }
    return st.Count == 0;
}
int count = 0;
foreach (var s in new[] { "()[]{}", "(]", "{[]}" })
    if (Valid(s)) count++;
Console.WriteLine(count);''',
java=r'''import java.util.*;

public class Main {
    static boolean valid(String s) {
        Deque<Character> st = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') { st.push(c); continue; }
            char open = c == ')' ? '(' : c == ']' ? '[' : '{';
            if (st.isEmpty() || st.pop() != open) return false;
        }
        return st.isEmpty();
    }
    public static void main(String[] args) {
        int count = 0;
        for (String s : new String[]{"()[]{}", "(]", "{[]}"})
            if (valid(s)) count++;
        System.out.println(count);
    }
}''',
py=r'''def valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    st = []
    for c in s:
        if c in "([{":
            st.append(c)
        elif not st or st.pop() != pairs[c]:
            return False
    return not st

print(sum(valid(s) for s in ["()[]{}", "(]", "{[]}"]))''',
cpp=r'''#include <iostream>
#include <stack>
#include <string>
#include <vector>
using namespace std;

bool valid(const string& s) {
    stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') { st.push(c); continue; }
        char open = c == ')' ? '(' : c == ']' ? '[' : '{';
        if (st.empty() || st.top() != open) return false;
        st.pop();
    }
    return st.empty();
}
int main() {
    int count = 0;
    for (string s : vector<string>{"()[]{}", "(]", "{[]}"})
        if (valid(s)) count++;
    cout << count << endl;
}''')

add("Stack", "Medium", "This evaluates an expression written in Reverse Polish Notation. What does it print?", ["6", "7", "4", "22"], "6",
"Numbers are pushed. An operator pops two numbers, applies itself and pushes the result. 13 / 5 = 2 (whole-number division), then 4 + 2 = 6. The order matters: the second pop is the left operand.",
cs=r'''using System;
using System.Collections.Generic;

string[] tokens = { "4", "13", "5", "/", "+" };
var st = new Stack<int>();
foreach (var t in tokens) {
    if (t == "+" || t == "-" || t == "*" || t == "/") {
        int b = st.Pop(), a = st.Pop();
        st.Push(t == "+" ? a + b : t == "-" ? a - b : t == "*" ? a * b : a / b);
    } else st.Push(int.Parse(t));
}
Console.WriteLine(st.Pop());''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        String[] tokens = {"4", "13", "5", "/", "+"};
        Deque<Integer> st = new ArrayDeque<>();
        for (String t : tokens) {
            if ("+-*/".contains(t)) {
                int b = st.pop(), a = st.pop();
                st.push(t.equals("+") ? a + b : t.equals("-") ? a - b : t.equals("*") ? a * b : a / b);
            } else st.push(Integer.parseInt(t));
        }
        System.out.println(st.pop());
    }
}''',
py=r'''tokens = ["4", "13", "5", "/", "+"]
st = []
for t in tokens:
    if t in "+-*/":
        b, a = st.pop(), st.pop()
        if t == "+": st.append(a + b)
        elif t == "-": st.append(a - b)
        elif t == "*": st.append(a * b)
        else: st.append(int(a / b))
    else:
        st.append(int(t))
print(st.pop())''',
cpp=r'''#include <iostream>
#include <stack>
#include <string>
#include <vector>
using namespace std;

int main() {
    vector<string> tokens = {"4", "13", "5", "/", "+"};
    stack<int> st;
    for (const string& t : tokens) {
        if (t == "+" || t == "-" || t == "*" || t == "/") {
            int b = st.top(); st.pop();
            int a = st.top(); st.pop();
            st.push(t == "+" ? a + b : t == "-" ? a - b : t == "*" ? a * b : a / b);
        } else st.push(stoi(t));
    }
    cout << st.top() << endl;
}''')

add("Stack", "Hard", "This stack can return its smallest value in O(1). What does it print?", ["2", "3", "5", "7"], "3",
"A second stack stores the minimum at each level. After pushing 5, 3, 7, 2 the minimums are 5, 3, 3, 2. Popping removes 2 from both stacks, so the minimum is back to 3.",
cs=r'''using System;
using System.Collections.Generic;

var ms = new MinStack();
foreach (int x in new[] { 5, 3, 7, 2 }) ms.Push(x);
ms.Pop();
Console.WriteLine(ms.Min());

class MinStack {
    Stack<int> data = new Stack<int>(), mins = new Stack<int>();
    public void Push(int x) {
        data.Push(x);
        mins.Push(mins.Count == 0 ? x : Math.Min(x, mins.Peek()));
    }
    public void Pop() { data.Pop(); mins.Pop(); }
    public int Min() => mins.Peek();
}''',
java=r'''import java.util.*;

public class Main {
    static class MinStack {
        Deque<Integer> data = new ArrayDeque<>(), mins = new ArrayDeque<>();
        void push(int x) {
            data.push(x);
            mins.push(mins.isEmpty() ? x : Math.min(x, mins.peek()));
        }
        void pop() { data.pop(); mins.pop(); }
        int min() { return mins.peek(); }
    }
    public static void main(String[] args) {
        MinStack ms = new MinStack();
        for (int x : new int[]{5, 3, 7, 2}) ms.push(x);
        ms.pop();
        System.out.println(ms.min());
    }
}''',
py=r'''class MinStack:
    def __init__(self):
        self.data, self.mins = [], []

    def push(self, x):
        self.data.append(x)
        self.mins.append(x if not self.mins else min(x, self.mins[-1]))

    def pop(self):
        self.data.pop()
        self.mins.pop()

    def min(self):
        return self.mins[-1]

ms = MinStack()
for x in [5, 3, 7, 2]:
    ms.push(x)
ms.pop()
print(ms.min())''',
cpp=r'''#include <iostream>
#include <stack>
#include <algorithm>
using namespace std;

class MinStack {
    stack<int> data, mins;
public:
    void push(int x) {
        data.push(x);
        mins.push(mins.empty() ? x : min(x, mins.top()));
    }
    void pop() { data.pop(); mins.pop(); }
    int getMin() { return mins.top(); }
};
int main() {
    MinStack ms;
    for (int x : {5, 3, 7, 2}) ms.push(x);
    ms.pop();
    cout << ms.getMin() << endl;
}''')

# ---------------- 8. Monotonic stack ----------------
add("Monotonic stack", "Easy", "For each number this finds the next bigger number to its right (-1 if none). What does it print?", ["4 2 4 -1 -1", "4 2 4 4 -1", "2 2 4 -1 -1", "4 4 4 -1 -1"], "4 2 4 -1 -1",
"The stack keeps indexes whose answer is not known yet. When a bigger number arrives, it pops them and gives them that number. 2 → 4, 1 → 2, 2 → 4, and 4 and 3 have nothing bigger after them.",
cs=r'''using System;
using System.Collections.Generic;

int[] a = { 2, 1, 2, 4, 3 };
int[] res = new int[a.Length];
Array.Fill(res, -1);
var st = new Stack<int>();
for (int i = 0; i < a.Length; i++) {
    while (st.Count > 0 && a[st.Peek()] < a[i]) res[st.Pop()] = a[i];
    st.Push(i);
}
Console.WriteLine(string.Join(" ", res));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {2, 1, 2, 4, 3};
        int[] res = new int[a.length];
        Arrays.fill(res, -1);
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < a.length; i++) {
            while (!st.isEmpty() && a[st.peek()] < a[i]) res[st.pop()] = a[i];
            st.push(i);
        }
        StringBuilder sb = new StringBuilder();
        for (int x : res) sb.append(sb.length() > 0 ? " " : "").append(x);
        System.out.println(sb);
    }
}''',
py=r'''a = [2, 1, 2, 4, 3]
res = [-1] * len(a)
st = []
for i, x in enumerate(a):
    while st and a[st[-1]] < x:
        res[st.pop()] = x
    st.append(i)
print(*res)''',
cpp=r'''#include <iostream>
#include <vector>
#include <stack>
using namespace std;

int main() {
    vector<int> a = {2, 1, 2, 4, 3};
    vector<int> res(a.size(), -1);
    stack<int> st;
    for (int i = 0; i < (int)a.size(); i++) {
        while (!st.empty() && a[st.top()] < a[i]) { res[st.top()] = a[i]; st.pop(); }
        st.push(i);
    }
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << endl;
}''')

add("Monotonic stack", "Medium", "Daily temperatures: for each day, how many days until a warmer day? What does it print?", ["1 1 4 2 1 1 0 0", "1 1 3 2 1 1 0 0", "1 1 4 1 1 1 0 0", "1 2 4 2 1 1 0 0"], "1 1 4 2 1 1 0 0",
"The stack holds days still waiting for a warmer day, coldest on top. Day 2 (75) waits until day 6 (76), which is 4 days. Each day is pushed and popped at most once, so this is O(n).",
cs=r'''using System;
using System.Collections.Generic;

int[] t = { 73, 74, 75, 71, 69, 72, 76, 73 };
int[] wait = new int[t.Length];
var st = new Stack<int>();
for (int i = 0; i < t.Length; i++) {
    while (st.Count > 0 && t[st.Peek()] < t[i]) {
        int j = st.Pop();
        wait[j] = i - j;
    }
    st.Push(i);
}
Console.WriteLine(string.Join(" ", wait));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] t = {73, 74, 75, 71, 69, 72, 76, 73};
        int[] wait = new int[t.length];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < t.length; i++) {
            while (!st.isEmpty() && t[st.peek()] < t[i]) {
                int j = st.pop();
                wait[j] = i - j;
            }
            st.push(i);
        }
        StringBuilder sb = new StringBuilder();
        for (int x : wait) sb.append(sb.length() > 0 ? " " : "").append(x);
        System.out.println(sb);
    }
}''',
py=r'''t = [73, 74, 75, 71, 69, 72, 76, 73]
wait = [0] * len(t)
st = []
for i, x in enumerate(t):
    while st and t[st[-1]] < x:
        j = st.pop()
        wait[j] = i - j
    st.append(i)
print(*wait)''',
cpp=r'''#include <iostream>
#include <vector>
#include <stack>
using namespace std;

int main() {
    vector<int> t = {73, 74, 75, 71, 69, 72, 76, 73};
    vector<int> wait(t.size(), 0);
    stack<int> st;
    for (int i = 0; i < (int)t.size(); i++) {
        while (!st.empty() && t[st.top()] < t[i]) {
            int j = st.top(); st.pop();
            wait[j] = i - j;
        }
        st.push(i);
    }
    for (size_t i = 0; i < wait.size(); i++) cout << (i ? " " : "") << wait[i];
    cout << endl;
}''')

add("Monotonic stack", "Hard", "This finds the largest rectangle in a histogram. What does it print?", ["6", "8", "10", "12"], "10",
"The stack keeps bars in increasing height. When a shorter bar arrives, each taller bar is popped and its rectangle is measured: its height times the distance to the new left edge. The best is height 5 across the bars 5 and 6, which is 10. Adding a 0 at the end empties the stack.",
cs=r'''using System;
using System.Collections.Generic;

int[] h = { 2, 1, 5, 6, 2, 3 };
var st = new Stack<int>();
int best = 0;
for (int i = 0; i <= h.Length; i++) {
    int cur = i == h.Length ? 0 : h[i];
    while (st.Count > 0 && h[st.Peek()] >= cur) {
        int height = h[st.Pop()];
        int left = st.Count == 0 ? -1 : st.Peek();
        best = Math.Max(best, height * (i - left - 1));
    }
    st.Push(i);
}
Console.WriteLine(best);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] h = {2, 1, 5, 6, 2, 3};
        Deque<Integer> st = new ArrayDeque<>();
        int best = 0;
        for (int i = 0; i <= h.length; i++) {
            int cur = i == h.length ? 0 : h[i];
            while (!st.isEmpty() && h[st.peek()] >= cur) {
                int height = h[st.pop()];
                int left = st.isEmpty() ? -1 : st.peek();
                best = Math.max(best, height * (i - left - 1));
            }
            st.push(i);
        }
        System.out.println(best);
    }
}''',
py=r'''h = [2, 1, 5, 6, 2, 3]
st, best = [], 0
for i in range(len(h) + 1):
    cur = 0 if i == len(h) else h[i]
    while st and h[st[-1]] >= cur:
        height = h[st.pop()]
        left = st[-1] if st else -1
        best = max(best, height * (i - left - 1))
    st.append(i)
print(best)''',
cpp=r'''#include <iostream>
#include <vector>
#include <stack>
#include <algorithm>
using namespace std;

int main() {
    vector<int> h = {2, 1, 5, 6, 2, 3};
    stack<int> st;
    int best = 0, n = h.size();
    for (int i = 0; i <= n; i++) {
        int cur = i == n ? 0 : h[i];
        while (!st.empty() && h[st.top()] >= cur) {
            int height = h[st.top()]; st.pop();
            int left = st.empty() ? -1 : st.top();
            best = max(best, height * (i - left - 1));
        }
        st.push(i);
    }
    cout << best << endl;
}''')
