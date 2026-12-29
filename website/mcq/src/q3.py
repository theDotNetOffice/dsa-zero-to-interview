from base import add

# ---------------- 9. Turn a linked list around ----------------
add("Turn a linked list around", "Easy", "The list is 1 → 2 → 3 → 4. What does this program print?", ["1 2 3 4", "4 3 2 1", "4", "2 1 4 3"], "4 3 2 1",
"Each step saves the next node, points the current node back to the previous one, then moves forward. At the end prev is the new head, so the list is printed in reverse. Time O(n), extra space O(1).",
cs=r'''using System;

Node head = null;
for (int v = 4; v >= 1; v--) head = new Node(v, head);

Node prev = null, cur = head;
while (cur != null) {
    Node next = cur.Next;
    cur.Next = prev;
    prev = cur;
    cur = next;
}
var sb = new System.Text.StringBuilder();
for (Node n = prev; n != null; n = n.Next) sb.Append(sb.Length > 0 ? " " : "").Append(n.Val);
Console.WriteLine(sb);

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
        for (int v = 4; v >= 1; v--) head = new Node(v, head);

        Node prev = null, cur = head;
        while (cur != null) {
            Node next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        StringBuilder sb = new StringBuilder();
        for (Node n = prev; n != null; n = n.next) sb.append(sb.length() > 0 ? " " : "").append(n.val);
        System.out.println(sb);
    }
}''',
py=r'''class Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt

head = None
for v in range(4, 0, -1):
    head = Node(v, head)

prev, cur = None, head
while cur:
    nxt = cur.next
    cur.next = prev
    prev = cur
    cur = nxt

out = []
n = prev
while n:
    out.append(n.val)
    n = n.next
print(*out)''',
cpp=r'''#include <iostream>
using namespace std;

struct Node {
    int val; Node* next;
    Node(int v, Node* n) : val(v), next(n) {}
};
int main() {
    Node* head = nullptr;
    for (int v = 4; v >= 1; v--) head = new Node(v, head);

    Node *prev = nullptr, *cur = head;
    while (cur) {
        Node* next = cur->next;
        cur->next = prev;
        prev = cur;
        cur = next;
    }
    for (Node* n = prev; n; n = n->next) cout << n->val << (n->next ? " " : "\n");
}''')

add("Turn a linked list around", "Medium", "This turns around only positions 2 to 4 of the list 1 → 2 → 3 → 4 → 5. What does it print?", ["1 4 3 2 5", "5 4 3 2 1", "1 2 4 3 5", "4 3 2 1 5"], "1 4 3 2 5",
"A dummy node in front makes the case of reversing from position 1 easy. The loop takes the node after cur and moves it to the front of the section, one at a time. Nodes 2, 3, 4 become 4, 3, 2 and the rest stays.",
cs=r'''using System;

Node head = null;
for (int v = 5; v >= 1; v--) head = new Node(v, head);

Node Reverse(Node h, int left, int right) {
    var dummy = new Node(0, h);
    Node before = dummy;
    for (int i = 1; i < left; i++) before = before.Next;
    Node cur = before.Next;
    for (int i = 0; i < right - left; i++) {
        Node move = cur.Next;
        cur.Next = move.Next;
        move.Next = before.Next;
        before.Next = move;
    }
    return dummy.Next;
}
var sb = new System.Text.StringBuilder();
for (Node n = Reverse(head, 2, 4); n != null; n = n.Next) sb.Append(sb.Length > 0 ? " " : "").Append(n.Val);
Console.WriteLine(sb);

class Node {
    public int Val; public Node Next;
    public Node(int v, Node n) { Val = v; Next = n; }
}''',
java=r'''public class Main {
    static class Node {
        int val; Node next;
        Node(int v, Node n) { val = v; next = n; }
    }
    static Node reverse(Node h, int left, int right) {
        Node dummy = new Node(0, h), before = dummy;
        for (int i = 1; i < left; i++) before = before.next;
        Node cur = before.next;
        for (int i = 0; i < right - left; i++) {
            Node move = cur.next;
            cur.next = move.next;
            move.next = before.next;
            before.next = move;
        }
        return dummy.next;
    }
    public static void main(String[] args) {
        Node head = null;
        for (int v = 5; v >= 1; v--) head = new Node(v, head);
        StringBuilder sb = new StringBuilder();
        for (Node n = reverse(head, 2, 4); n != null; n = n.next) sb.append(sb.length() > 0 ? " " : "").append(n.val);
        System.out.println(sb);
    }
}''',
py=r'''class Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt

def reverse(h, left, right):
    dummy = Node(0, h)
    before = dummy
    for _ in range(left - 1):
        before = before.next
    cur = before.next
    for _ in range(right - left):
        move = cur.next
        cur.next = move.next
        move.next = before.next
        before.next = move
    return dummy.next

head = None
for v in range(5, 0, -1):
    head = Node(v, head)

out, n = [], reverse(head, 2, 4)
while n:
    out.append(n.val)
    n = n.next
print(*out)''',
cpp=r'''#include <iostream>
using namespace std;

struct Node {
    int val; Node* next;
    Node(int v, Node* n) : val(v), next(n) {}
};
Node* reverse(Node* h, int left, int right) {
    Node dummy(0, h);
    Node* before = &dummy;
    for (int i = 1; i < left; i++) before = before->next;
    Node* cur = before->next;
    for (int i = 0; i < right - left; i++) {
        Node* move = cur->next;
        cur->next = move->next;
        move->next = before->next;
        before->next = move;
    }
    return dummy.next;
}
int main() {
    Node* head = nullptr;
    for (int v = 5; v >= 1; v--) head = new Node(v, head);
    for (Node* n = reverse(head, 2, 4); n; n = n->next) cout << n->val << (n->next ? " " : "\n");
}''')

add("Turn a linked list around", "Hard", "This turns the list 1 → 2 → … → 8 around in groups of 3. A last group shorter than 3 stays as it is. What does it print?", ["3 2 1 6 5 4 7 8", "3 2 1 6 5 4 8 7", "8 7 6 5 4 3 2 1", "1 2 3 4 5 6 7 8"], "3 2 1 6 5 4 7 8",
"Before reversing a group it first checks that k nodes exist. Groups 1-2-3 and 4-5-6 are turned around. Only 7 and 8 are left, which is fewer than 3, so they keep their order. This is a common Microsoft and Amazon question.",
cs=r'''using System;

Node ReverseK(Node head, int k) {
    Node check = head;
    for (int i = 0; i < k; i++) {
        if (check == null) return head;
        check = check.Next;
    }
    Node prev = ReverseK(check, k), cur = head;
    for (int i = 0; i < k; i++) {
        Node next = cur.Next;
        cur.Next = prev;
        prev = cur;
        cur = next;
    }
    return prev;
}
Node head = null;
for (int v = 8; v >= 1; v--) head = new Node(v, head);
var sb = new System.Text.StringBuilder();
for (Node n = ReverseK(head, 3); n != null; n = n.Next) sb.Append(sb.Length > 0 ? " " : "").Append(n.Val);
Console.WriteLine(sb);

class Node {
    public int Val; public Node Next;
    public Node(int v, Node n) { Val = v; Next = n; }
}''',
java=r'''public class Main {
    static class Node {
        int val; Node next;
        Node(int v, Node n) { val = v; next = n; }
    }
    static Node reverseK(Node head, int k) {
        Node check = head;
        for (int i = 0; i < k; i++) {
            if (check == null) return head;
            check = check.next;
        }
        Node prev = reverseK(check, k), cur = head;
        for (int i = 0; i < k; i++) {
            Node next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }
    public static void main(String[] args) {
        Node head = null;
        for (int v = 8; v >= 1; v--) head = new Node(v, head);
        StringBuilder sb = new StringBuilder();
        for (Node n = reverseK(head, 3); n != null; n = n.next) sb.append(sb.length() > 0 ? " " : "").append(n.val);
        System.out.println(sb);
    }
}''',
py=r'''class Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt

def reverse_k(head, k):
    check = head
    for _ in range(k):
        if not check:
            return head
        check = check.next
    prev, cur = reverse_k(check, k), head
    for _ in range(k):
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

head = None
for v in range(8, 0, -1):
    head = Node(v, head)

out, n = [], reverse_k(head, 3)
while n:
    out.append(n.val)
    n = n.next
print(*out)''',
cpp=r'''#include <iostream>
using namespace std;

struct Node {
    int val; Node* next;
    Node(int v, Node* n) : val(v), next(n) {}
};
Node* reverseK(Node* head, int k) {
    Node* check = head;
    for (int i = 0; i < k; i++) {
        if (!check) return head;
        check = check->next;
    }
    Node *prev = reverseK(check, k), *cur = head;
    for (int i = 0; i < k; i++) {
        Node* next = cur->next;
        cur->next = prev;
        prev = cur;
        cur = next;
    }
    return prev;
}
int main() {
    Node* head = nullptr;
    for (int v = 8; v >= 1; v--) head = new Node(v, head);
    for (Node* n = reverseK(head, 3); n; n = n->next) cout << n->val << (n->next ? " " : "\n");
}''')

# ---------------- 10. Merge intervals ----------------
add("Merge intervals", "Easy", "What does this program print?", ["1-6 8-10 15-18", "1-3 2-6 8-10 15-18", "1-10 15-18", "1-6 8-18"], "1-6 8-10 15-18",
"After sorting by start, each interval either overlaps the last merged one (start ≤ last end) and stretches it, or starts a new one. [1,3] and [2,6] overlap and become [1,6]; the others do not touch. Sorting makes it O(n log n).",
cs=r'''using System;
using System.Collections.Generic;
using System.Linq;

int[][] iv = { new[] { 1, 3 }, new[] { 8, 10 }, new[] { 2, 6 }, new[] { 15, 18 } };
var merged = new List<int[]>();
foreach (var cur in iv.OrderBy(x => x[0])) {
    if (merged.Count > 0 && cur[0] <= merged[^1][1])
        merged[^1][1] = Math.Max(merged[^1][1], cur[1]);
    else
        merged.Add(new[] { cur[0], cur[1] });
}
Console.WriteLine(string.Join(" ", merged.Select(m => $"{m[0]}-{m[1]}")));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[][] iv = {{1, 3}, {8, 10}, {2, 6}, {15, 18}};
        Arrays.sort(iv, (a, b) -> a[0] - b[0]);
        List<int[]> merged = new ArrayList<>();
        for (int[] cur : iv) {
            if (!merged.isEmpty() && cur[0] <= merged.get(merged.size() - 1)[1]) {
                int[] last = merged.get(merged.size() - 1);
                last[1] = Math.max(last[1], cur[1]);
            } else merged.add(new int[]{cur[0], cur[1]});
        }
        StringJoiner sj = new StringJoiner(" ");
        for (int[] m : merged) sj.add(m[0] + "-" + m[1]);
        System.out.println(sj);
    }
}''',
py=r'''iv = [[1, 3], [8, 10], [2, 6], [15, 18]]
merged = []
for start, end in sorted(iv):
    if merged and start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)
    else:
        merged.append([start, end])
print(" ".join(f"{s}-{e}" for s, e in merged))''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<vector<int>> iv = {{1, 3}, {8, 10}, {2, 6}, {15, 18}};
    sort(iv.begin(), iv.end());
    vector<vector<int>> merged;
    for (auto& cur : iv) {
        if (!merged.empty() && cur[0] <= merged.back()[1])
            merged.back()[1] = max(merged.back()[1], cur[1]);
        else
            merged.push_back(cur);
    }
    for (size_t i = 0; i < merged.size(); i++)
        cout << (i ? " " : "") << merged[i][0] << "-" << merged[i][1];
    cout << endl;
}''')

add("Merge intervals", "Medium", "The intervals are sorted and do not overlap. This inserts [4, 8]. What does it print?", ["1-2 3-10 12-16", "1-2 3-8 8-10 12-16", "1-10 12-16", "1-2 3-5 4-8 12-16"], "1-2 3-10 12-16",
"It works in three parts: copy intervals that end before 4, merge every interval that overlaps [4, 8] into it, then copy the rest. [3,5], [6,7] and [8,10] all overlap and become [3,10]. This is O(n) with no sorting.",
cs=r'''using System;
using System.Collections.Generic;
using System.Linq;

int[][] iv = { new[] { 1, 2 }, new[] { 3, 5 }, new[] { 6, 7 }, new[] { 8, 10 }, new[] { 12, 16 } };
int s = 4, e = 8, i = 0;
var res = new List<int[]>();
while (i < iv.Length && iv[i][1] < s) res.Add(iv[i++]);
while (i < iv.Length && iv[i][0] <= e) {
    s = Math.Min(s, iv[i][0]);
    e = Math.Max(e, iv[i][1]);
    i++;
}
res.Add(new[] { s, e });
while (i < iv.Length) res.Add(iv[i++]);
Console.WriteLine(string.Join(" ", res.Select(m => $"{m[0]}-{m[1]}")));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[][] iv = {{1, 2}, {3, 5}, {6, 7}, {8, 10}, {12, 16}};
        int s = 4, e = 8, i = 0;
        List<int[]> res = new ArrayList<>();
        while (i < iv.length && iv[i][1] < s) res.add(iv[i++]);
        while (i < iv.length && iv[i][0] <= e) {
            s = Math.min(s, iv[i][0]);
            e = Math.max(e, iv[i][1]);
            i++;
        }
        res.add(new int[]{s, e});
        while (i < iv.length) res.add(iv[i++]);
        StringJoiner sj = new StringJoiner(" ");
        for (int[] m : res) sj.add(m[0] + "-" + m[1]);
        System.out.println(sj);
    }
}''',
py=r'''iv = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]
s, e, i = 4, 8, 0
res = []
while i < len(iv) and iv[i][1] < s:
    res.append(iv[i]); i += 1
while i < len(iv) and iv[i][0] <= e:
    s = min(s, iv[i][0])
    e = max(e, iv[i][1])
    i += 1
res.append([s, e])
res.extend(iv[i:])
print(" ".join(f"{a}-{b}" for a, b in res))''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<vector<int>> iv = {{1, 2}, {3, 5}, {6, 7}, {8, 10}, {12, 16}};
    int s = 4, e = 8, n = iv.size(), i = 0;
    vector<vector<int>> res;
    while (i < n && iv[i][1] < s) res.push_back(iv[i++]);
    while (i < n && iv[i][0] <= e) {
        s = min(s, iv[i][0]);
        e = max(e, iv[i][1]);
        i++;
    }
    res.push_back({s, e});
    while (i < n) res.push_back(iv[i++]);
    for (size_t k = 0; k < res.size(); k++)
        cout << (k ? " " : "") << res[k][0] << "-" << res[k][1];
    cout << endl;
}''')

add("Merge intervals", "Hard", "Meetings are [1,4], [2,5], [7,9], [3,6]. This finds the fewest meeting rooms needed. What does it print?", ["1", "2", "3", "4"], "3",
"Starts and ends are sorted separately. Each start needs a room, unless a meeting has already ended by then, whose room is reused. At time 3 three meetings are running ([1,4], [2,5], [3,6]), so 3 rooms are needed.",
cs=r'''using System;
using System.Linq;

int[][] m = { new[] { 1, 4 }, new[] { 2, 5 }, new[] { 7, 9 }, new[] { 3, 6 } };
int[] starts = m.Select(x => x[0]).OrderBy(x => x).ToArray();
int[] ends = m.Select(x => x[1]).OrderBy(x => x).ToArray();
int rooms = 0, best = 0, j = 0;
foreach (int s in starts) {
    while (ends[j] <= s) { j++; rooms--; }
    rooms++;
    best = Math.Max(best, rooms);
}
Console.WriteLine(best);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[][] m = {{1, 4}, {2, 5}, {7, 9}, {3, 6}};
        int n = m.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) { starts[i] = m[i][0]; ends[i] = m[i][1]; }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int rooms = 0, best = 0, j = 0;
        for (int s : starts) {
            while (ends[j] <= s) { j++; rooms--; }
            rooms++;
            best = Math.max(best, rooms);
        }
        System.out.println(best);
    }
}''',
py=r'''m = [[1, 4], [2, 5], [7, 9], [3, 6]]
starts = sorted(x[0] for x in m)
ends = sorted(x[1] for x in m)
rooms = best = j = 0
for s in starts:
    while ends[j] <= s:
        j += 1
        rooms -= 1
    rooms += 1
    best = max(best, rooms)
print(best)''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<vector<int>> m = {{1, 4}, {2, 5}, {7, 9}, {3, 6}};
    vector<int> starts, ends;
    for (auto& x : m) { starts.push_back(x[0]); ends.push_back(x[1]); }
    sort(starts.begin(), starts.end());
    sort(ends.begin(), ends.end());
    int rooms = 0, best = 0, j = 0;
    for (int s : starts) {
        while (ends[j] <= s) { j++; rooms--; }
        rooms++;
        best = max(best, rooms);
    }
    cout << best << endl;
}''')

# ---------------- 11. Cyclic sort ----------------
add("Cyclic sort", "Easy", "The array holds the numbers 0 to 4 with one missing. This places each number at its own index. What does it print?", ["0", "2", "4", "5"], "2",
"Cyclic sort swaps each number into the index equal to its value (the number n has no slot and is skipped). After that, the first index i where a[i] != i is the missing number: 2.",
cs=r'''using System;

int[] a = { 4, 0, 3, 1 };
int n = a.Length, i = 0;
while (i < n) {
    int v = a[i];
    if (v < n && a[v] != v) (a[i], a[v]) = (a[v], a[i]);
    else i++;
}
int missing = n;
for (int k = 0; k < n; k++)
    if (a[k] != k) { missing = k; break; }
Console.WriteLine(missing);''',
java=r'''public class Main {
    public static void main(String[] args) {
        int[] a = {4, 0, 3, 1};
        int n = a.length, i = 0;
        while (i < n) {
            int v = a[i];
            if (v < n && a[v] != v) { a[i] = a[v]; a[v] = v; }
            else i++;
        }
        int missing = n;
        for (int k = 0; k < n; k++)
            if (a[k] != k) { missing = k; break; }
        System.out.println(missing);
    }
}''',
py=r'''a = [4, 0, 3, 1]
n, i = len(a), 0
while i < n:
    v = a[i]
    if v < n and a[v] != v:
        a[i], a[v] = a[v], a[i]
    else:
        i += 1
missing = next((k for k in range(n) if a[k] != k), n)
print(missing)''',
cpp=r'''#include <iostream>
#include <vector>
#include <utility>
using namespace std;

int main() {
    vector<int> a = {4, 0, 3, 1};
    int n = a.size(), i = 0;
    while (i < n) {
        int v = a[i];
        if (v < n && a[v] != v) swap(a[i], a[v]);
        else i++;
    }
    int missing = n;
    for (int k = 0; k < n; k++)
        if (a[k] != k) { missing = k; break; }
    cout << missing << endl;
}''')

add("Cyclic sort", "Medium", "The numbers should be 1 to 8, but some repeat and some are missing. What does this print?", ["5 6", "2 3", "5", "6 7"], "5 6",
"Each number v is swapped to index v - 1 unless that slot already holds v. When this ends, any index i that does not hold i + 1 shows a missing number. Positions 4 and 5 hold extra copies, so 5 and 6 are missing.",
cs=r'''using System;
using System.Collections.Generic;

int[] a = { 4, 3, 2, 7, 8, 2, 3, 1 };
int i = 0;
while (i < a.Length) {
    int j = a[i] - 1;
    if (a[i] != a[j]) (a[i], a[j]) = (a[j], a[i]);
    else i++;
}
var missing = new List<int>();
for (int k = 0; k < a.Length; k++)
    if (a[k] != k + 1) missing.Add(k + 1);
Console.WriteLine(string.Join(" ", missing));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {4, 3, 2, 7, 8, 2, 3, 1};
        int i = 0;
        while (i < a.length) {
            int j = a[i] - 1;
            if (a[i] != a[j]) { int t = a[i]; a[i] = a[j]; a[j] = t; }
            else i++;
        }
        StringJoiner sj = new StringJoiner(" ");
        for (int k = 0; k < a.length; k++)
            if (a[k] != k + 1) sj.add(String.valueOf(k + 1));
        System.out.println(sj);
    }
}''',
py=r'''a = [4, 3, 2, 7, 8, 2, 3, 1]
i = 0
while i < len(a):
    j = a[i] - 1
    if a[i] != a[j]:
        a[i], a[j] = a[j], a[i]
    else:
        i += 1
print(*[k + 1 for k in range(len(a)) if a[k] != k + 1])''',
cpp=r'''#include <iostream>
#include <vector>
#include <utility>
using namespace std;

int main() {
    vector<int> a = {4, 3, 2, 7, 8, 2, 3, 1};
    int i = 0, n = a.size();
    while (i < n) {
        int j = a[i] - 1;
        if (a[i] != a[j]) swap(a[i], a[j]);
        else i++;
    }
    bool first = true;
    for (int k = 0; k < n; k++)
        if (a[k] != k + 1) { cout << (first ? "" : " ") << k + 1; first = false; }
    cout << endl;
}''')

add("Cyclic sort", "Hard", "This finds the smallest positive number that is not in the array, in O(n) time and O(1) space. What does it print?", ["1", "2", "5", "-1"], "2",
"Only values from 1 to n are moved, each to index v - 1; negatives and large values are left alone. After this the array is [1, -1, 3, 4]. Index 1 does not hold 2, so the answer is 2. This is a common Amazon and Google question.",
cs=r'''using System;

int[] a = { 3, 4, -1, 1 };
int n = a.Length;
for (int i = 0; i < n; i++)
    while (a[i] > 0 && a[i] <= n && a[a[i] - 1] != a[i]) {
        int j = a[i] - 1;
        (a[i], a[j]) = (a[j], a[i]);
    }
int ans = n + 1;
for (int k = 0; k < n; k++)
    if (a[k] != k + 1) { ans = k + 1; break; }
Console.WriteLine(ans);''',
java=r'''public class Main {
    public static void main(String[] args) {
        int[] a = {3, 4, -1, 1};
        int n = a.length;
        for (int i = 0; i < n; i++)
            while (a[i] > 0 && a[i] <= n && a[a[i] - 1] != a[i]) {
                int j = a[i] - 1, t = a[i];
                a[i] = a[j]; a[j] = t;
            }
        int ans = n + 1;
        for (int k = 0; k < n; k++)
            if (a[k] != k + 1) { ans = k + 1; break; }
        System.out.println(ans);
    }
}''',
py=r'''a = [3, 4, -1, 1]
n = len(a)
for i in range(n):
    while 0 < a[i] <= n and a[a[i] - 1] != a[i]:
        j = a[i] - 1
        a[i], a[j] = a[j], a[i]
ans = next((k + 1 for k in range(n) if a[k] != k + 1), n + 1)
print(ans)''',
cpp=r'''#include <iostream>
#include <vector>
#include <utility>
using namespace std;

int main() {
    vector<int> a = {3, 4, -1, 1};
    int n = a.size();
    for (int i = 0; i < n; i++)
        while (a[i] > 0 && a[i] <= n && a[a[i] - 1] != a[i])
            swap(a[i], a[a[i] - 1]);
    int ans = n + 1;
    for (int k = 0; k < n; k++)
        if (a[k] != k + 1) { ans = k + 1; break; }
    cout << ans << endl;
}''')
