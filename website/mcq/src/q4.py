from base import add

TREE_NOTE = "The tree is 1 with children 2 and 3; 2 has children 4 and 5; 3 has only a right child 6."

CS_NODE = '''
class Node {
    public int Val; public Node L, R;
    public Node(int v, Node l = null, Node r = null) { Val = v; L = l; R = r; }
}'''
JAVA_NODE = '''    static class Node {
        int val; Node l, r;
        Node(int v) { val = v; }
        Node(int v, Node l, Node r) { val = v; this.l = l; this.r = r; }
    }'''
PY_NODE = '''class Node:
    def __init__(self, val, l=None, r=None):
        self.val, self.l, self.r = val, l, r
'''
CPP_NODE = '''struct Node {
    int val; Node *l, *r;
    Node(int v, Node* l = nullptr, Node* r = nullptr) : val(v), l(l), r(r) {}
};'''
CS_ROOT = "var root = new Node(1, new Node(2, new Node(4), new Node(5)), new Node(3, null, new Node(6)));"
JAVA_ROOT = "Node root = new Node(1, new Node(2, new Node(4), new Node(5)), new Node(3, null, new Node(6)));"
PY_ROOT = "root = Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))"
CPP_ROOT = "Node* root = new Node(1, new Node(2, new Node(4), new Node(5)), new Node(3, nullptr, new Node(6)));"

# ---------------- 12. Tree depth first ----------------
add("Tree depth first", "Easy", TREE_NOTE + " What does this program print?", ["4 2 5 1 3 6", "1 2 4 5 3 6", "4 5 2 6 3 1", "1 2 3 4 5 6"], "4 2 5 1 3 6",
"This is in-order: left subtree, then the node, then the right subtree. 1 2 4 5 3 6 would be pre-order, 4 5 2 6 3 1 post-order, and 1 2 3 4 5 6 level order.",
cs=r'''using System;
using System.Collections.Generic;

''' + CS_ROOT + r'''
var out_ = new List<int>();
void Visit(Node n) {
    if (n == null) return;
    Visit(n.L);
    out_.Add(n.Val);
    Visit(n.R);
}
Visit(root);
Console.WriteLine(string.Join(" ", out_));
''' + CS_NODE,
java=r'''import java.util.*;

public class Main {
''' + JAVA_NODE + r'''
    static List<Integer> out = new ArrayList<>();
    static void visit(Node n) {
        if (n == null) return;
        visit(n.l);
        out.add(n.val);
        visit(n.r);
    }
    public static void main(String[] args) {
        ''' + JAVA_ROOT + r'''
        visit(root);
        StringJoiner sj = new StringJoiner(" ");
        for (int v : out) sj.add(String.valueOf(v));
        System.out.println(sj);
    }
}''',
py=PY_NODE + r'''
def visit(n, out):
    if not n:
        return
    visit(n.l, out)
    out.append(n.val)
    visit(n.r, out)

''' + PY_ROOT + r'''
out = []
visit(root, out)
print(*out)''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

''' + CPP_NODE + r'''
void visit(Node* n, vector<int>& out) {
    if (!n) return;
    visit(n->l, out);
    out.push_back(n->val);
    visit(n->r, out);
}
int main() {
    ''' + CPP_ROOT + r'''
    vector<int> out;
    visit(root, out);
    for (size_t i = 0; i < out.size(); i++) cout << (i ? " " : "") << out[i];
    cout << endl;
}''')

add("Tree depth first", "Medium", TREE_NOTE + " Each path from the root to a leaf makes a number (for example 1 → 2 → 4 makes 124). This adds them up. What does it print?", ["21", "136", "385", "375"], "385",
"The number so far is passed down: at each node it becomes num * 10 + value. Only leaves add to the total. The leaf numbers are 124, 125 and 136, which add up to 385.",
cs=r'''using System;

''' + CS_ROOT + r'''
int Sum(Node n, int num) {
    if (n == null) return 0;
    num = num * 10 + n.Val;
    if (n.L == null && n.R == null) return num;
    return Sum(n.L, num) + Sum(n.R, num);
}
Console.WriteLine(Sum(root, 0));
''' + CS_NODE,
java=r'''public class Main {
''' + JAVA_NODE + r'''
    static int sum(Node n, int num) {
        if (n == null) return 0;
        num = num * 10 + n.val;
        if (n.l == null && n.r == null) return num;
        return sum(n.l, num) + sum(n.r, num);
    }
    public static void main(String[] args) {
        ''' + JAVA_ROOT + r'''
        System.out.println(sum(root, 0));
    }
}''',
py=PY_NODE + r'''
def total(n, num):
    if not n:
        return 0
    num = num * 10 + n.val
    if not n.l and not n.r:
        return num
    return total(n.l, num) + total(n.r, num)

''' + PY_ROOT + r'''
print(total(root, 0))''',
cpp=r'''#include <iostream>
using namespace std;

''' + CPP_NODE + r'''
int sum(Node* n, int num) {
    if (!n) return 0;
    num = num * 10 + n->val;
    if (!n->l && !n->r) return num;
    return sum(n->l, num) + sum(n->r, num);
}
int main() {
    ''' + CPP_ROOT + r'''
    cout << sum(root, 0) << endl;
}''')

add("Tree depth first", "Hard", TREE_NOTE + " This finds the diameter: the number of edges on the longest path between any two nodes. What does it print?", ["3", "4", "5", "6"], "4",
"height() returns the height of each subtree, and at every node the path through it is left height + right height. The longest path is 4 → 2 → 1 → 3 → 6, which has 5 nodes but 4 edges. Counting nodes instead of edges is the usual mistake.",
cs=r'''using System;

''' + CS_ROOT + r'''
int best = 0;
int Height(Node n) {
    if (n == null) return 0;
    int l = Height(n.L), r = Height(n.R);
    best = Math.Max(best, l + r);
    return 1 + Math.Max(l, r);
}
Height(root);
Console.WriteLine(best);
''' + CS_NODE,
java=r'''public class Main {
''' + JAVA_NODE + r'''
    static int best = 0;
    static int height(Node n) {
        if (n == null) return 0;
        int l = height(n.l), r = height(n.r);
        best = Math.max(best, l + r);
        return 1 + Math.max(l, r);
    }
    public static void main(String[] args) {
        ''' + JAVA_ROOT + r'''
        height(root);
        System.out.println(best);
    }
}''',
py=PY_NODE + r'''
best = 0

def height(n):
    global best
    if not n:
        return 0
    l, r = height(n.l), height(n.r)
    best = max(best, l + r)
    return 1 + max(l, r)

''' + PY_ROOT + r'''
height(root)
print(best)''',
cpp=r'''#include <iostream>
#include <algorithm>
using namespace std;

''' + CPP_NODE + r'''
int best = 0;
int height(Node* n) {
    if (!n) return 0;
    int l = height(n->l), r = height(n->r);
    best = max(best, l + r);
    return 1 + max(l, r);
}
int main() {
    ''' + CPP_ROOT + r'''
    height(root);
    cout << best << endl;
}''')

# ---------------- 13. Tree level by level ----------------
add("Tree level by level", "Easy", TREE_NOTE + " This adds up the values on each level. What does it print?", ["1 5 15", "1 2 3", "1 5 9 6", "21"], "1 5 15",
"A queue processes the tree one level at a time; the queue size at the start of each round is the size of that level. The levels are [1], [2, 3] and [4, 5, 6], so the sums are 1, 5 and 15.",
cs=r'''using System;
using System.Collections.Generic;

''' + CS_ROOT + r'''
var q = new Queue<Node>();
q.Enqueue(root);
var sums = new List<int>();
while (q.Count > 0) {
    int size = q.Count, sum = 0;
    for (int i = 0; i < size; i++) {
        var n = q.Dequeue();
        sum += n.Val;
        if (n.L != null) q.Enqueue(n.L);
        if (n.R != null) q.Enqueue(n.R);
    }
    sums.Add(sum);
}
Console.WriteLine(string.Join(" ", sums));
''' + CS_NODE,
java=r'''import java.util.*;

public class Main {
''' + JAVA_NODE + r'''
    public static void main(String[] args) {
        ''' + JAVA_ROOT + r'''
        Queue<Node> q = new ArrayDeque<>();
        q.add(root);
        StringJoiner sj = new StringJoiner(" ");
        while (!q.isEmpty()) {
            int size = q.size(), sum = 0;
            for (int i = 0; i < size; i++) {
                Node n = q.poll();
                sum += n.val;
                if (n.l != null) q.add(n.l);
                if (n.r != null) q.add(n.r);
            }
            sj.add(String.valueOf(sum));
        }
        System.out.println(sj);
    }
}''',
py=r'''from collections import deque

''' + PY_NODE + r'''
''' + PY_ROOT + r'''
q = deque([root])
sums = []
while q:
    s = 0
    for _ in range(len(q)):
        n = q.popleft()
        s += n.val
        if n.l: q.append(n.l)
        if n.r: q.append(n.r)
    sums.append(s)
print(*sums)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
using namespace std;

''' + CPP_NODE + r'''
int main() {
    ''' + CPP_ROOT + r'''
    queue<Node*> q;
    q.push(root);
    vector<int> sums;
    while (!q.empty()) {
        int size = q.size(), sum = 0;
        for (int i = 0; i < size; i++) {
            Node* n = q.front(); q.pop();
            sum += n->val;
            if (n->l) q.push(n->l);
            if (n->r) q.push(n->r);
        }
        sums.push_back(sum);
    }
    for (size_t i = 0; i < sums.size(); i++) cout << (i ? " " : "") << sums[i];
    cout << endl;
}''')

add("Tree level by level", "Medium", TREE_NOTE + " This prints the right side view: the last node of each level. What does it print?", ["1 3 6", "1 2 4", "1 3", "1 3 5"], "1 3 6",
"Level by level, the last node taken from the queue in each round is the one you would see from the right. Those are 1, 3 and 6. A trap: \"always go right\" works here, but fails on trees where a deeper left node sticks out.",
cs=r'''using System;
using System.Collections.Generic;

''' + CS_ROOT + r'''
var q = new Queue<Node>();
q.Enqueue(root);
var view = new List<int>();
while (q.Count > 0) {
    int size = q.Count;
    for (int i = 0; i < size; i++) {
        var n = q.Dequeue();
        if (i == size - 1) view.Add(n.Val);
        if (n.L != null) q.Enqueue(n.L);
        if (n.R != null) q.Enqueue(n.R);
    }
}
Console.WriteLine(string.Join(" ", view));
''' + CS_NODE,
java=r'''import java.util.*;

public class Main {
''' + JAVA_NODE + r'''
    public static void main(String[] args) {
        ''' + JAVA_ROOT + r'''
        Queue<Node> q = new ArrayDeque<>();
        q.add(root);
        StringJoiner sj = new StringJoiner(" ");
        while (!q.isEmpty()) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                Node n = q.poll();
                if (i == size - 1) sj.add(String.valueOf(n.val));
                if (n.l != null) q.add(n.l);
                if (n.r != null) q.add(n.r);
            }
        }
        System.out.println(sj);
    }
}''',
py=r'''from collections import deque

''' + PY_NODE + r'''
''' + PY_ROOT + r'''
q = deque([root])
view = []
while q:
    size = len(q)
    for i in range(size):
        n = q.popleft()
        if i == size - 1:
            view.append(n.val)
        if n.l: q.append(n.l)
        if n.r: q.append(n.r)
print(*view)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
using namespace std;

''' + CPP_NODE + r'''
int main() {
    ''' + CPP_ROOT + r'''
    queue<Node*> q;
    q.push(root);
    vector<int> view;
    while (!q.empty()) {
        int size = q.size();
        for (int i = 0; i < size; i++) {
            Node* n = q.front(); q.pop();
            if (i == size - 1) view.push_back(n->val);
            if (n->l) q.push(n->l);
            if (n->r) q.push(n->r);
        }
    }
    for (size_t i = 0; i < view.size(); i++) cout << (i ? " " : "") << view[i];
    cout << endl;
}''')

add("Tree level by level", "Hard", TREE_NOTE + " This is a zigzag level order: left to right, then right to left, and so on. What does it print?", ["1 2 3 4 5 6", "1 3 2 4 5 6", "1 3 2 6 5 4", "1 2 3 6 5 4"], "1 3 2 4 5 6",
"Children are always added to the queue left to right; only the printed order of a level is flipped on odd levels. Level 0 is 1, level 1 is reversed to 3 2, and level 2 goes left to right again: 4 5 6.",
cs=r'''using System;
using System.Collections.Generic;

''' + CS_ROOT + r'''
var q = new Queue<Node>();
q.Enqueue(root);
var result = new List<int>();
bool leftToRight = true;
while (q.Count > 0) {
    int size = q.Count;
    var level = new List<int>();
    for (int i = 0; i < size; i++) {
        var n = q.Dequeue();
        level.Add(n.Val);
        if (n.L != null) q.Enqueue(n.L);
        if (n.R != null) q.Enqueue(n.R);
    }
    if (!leftToRight) level.Reverse();
    result.AddRange(level);
    leftToRight = !leftToRight;
}
Console.WriteLine(string.Join(" ", result));
''' + CS_NODE,
java=r'''import java.util.*;

public class Main {
''' + JAVA_NODE + r'''
    public static void main(String[] args) {
        ''' + JAVA_ROOT + r'''
        Queue<Node> q = new ArrayDeque<>();
        q.add(root);
        List<Integer> result = new ArrayList<>();
        boolean leftToRight = true;
        while (!q.isEmpty()) {
            int size = q.size();
            List<Integer> level = new ArrayList<>();
            for (int i = 0; i < size; i++) {
                Node n = q.poll();
                level.add(n.val);
                if (n.l != null) q.add(n.l);
                if (n.r != null) q.add(n.r);
            }
            if (!leftToRight) Collections.reverse(level);
            result.addAll(level);
            leftToRight = !leftToRight;
        }
        StringJoiner sj = new StringJoiner(" ");
        for (int v : result) sj.add(String.valueOf(v));
        System.out.println(sj);
    }
}''',
py=r'''from collections import deque

''' + PY_NODE + r'''
''' + PY_ROOT + r'''
q = deque([root])
result, left_to_right = [], True
while q:
    level = []
    for _ in range(len(q)):
        n = q.popleft()
        level.append(n.val)
        if n.l: q.append(n.l)
        if n.r: q.append(n.r)
    result += level if left_to_right else level[::-1]
    left_to_right = not left_to_right
print(*result)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <algorithm>
using namespace std;

''' + CPP_NODE + r'''
int main() {
    ''' + CPP_ROOT + r'''
    queue<Node*> q;
    q.push(root);
    vector<int> result;
    bool leftToRight = true;
    while (!q.empty()) {
        int size = q.size();
        vector<int> level;
        for (int i = 0; i < size; i++) {
            Node* n = q.front(); q.pop();
            level.push_back(n->val);
            if (n->l) q.push(n->l);
            if (n->r) q.push(n->r);
        }
        if (!leftToRight) reverse(level.begin(), level.end());
        result.insert(result.end(), level.begin(), level.end());
        leftToRight = !leftToRight;
    }
    for (size_t i = 0; i < result.size(); i++) cout << (i ? " " : "") << result[i];
    cout << endl;
}''')

# ---------------- 14. Heap and top K ----------------
add("Heap and top K", "Easy", "This keeps a min-heap of size k = 2. What does it print?", ["4", "5", "6", "2"], "5",
"The heap holds only the 2 largest numbers seen so far; when it grows past 2, the smallest is removed. At the end it holds 5 and 6, and the top of a min-heap is the smaller one, 5. That is the 2nd largest. Time O(n log k).",
cs=r'''using System;
using System.Collections.Generic;

int[] a = { 3, 2, 1, 5, 6, 4 };
int k = 2;
var heap = new PriorityQueue<int, int>();
foreach (int x in a) {
    heap.Enqueue(x, x);
    if (heap.Count > k) heap.Dequeue();
}
Console.WriteLine(heap.Peek());''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {3, 2, 1, 5, 6, 4};
        int k = 2;
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int x : a) {
            heap.add(x);
            if (heap.size() > k) heap.poll();
        }
        System.out.println(heap.peek());
    }
}''',
py=r'''import heapq

a = [3, 2, 1, 5, 6, 4]
k = 2
heap = []
for x in a:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)
print(heap[0])''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <functional>
using namespace std;

int main() {
    vector<int> a = {3, 2, 1, 5, 6, 4};
    int k = 2;
    priority_queue<int, vector<int>, greater<int>> heap;
    for (int x : a) {
        heap.push(x);
        if ((int)heap.size() > k) heap.pop();
    }
    cout << heap.top() << endl;
}''')

add("Heap and top K", "Medium", "This finds the k = 2 most frequent numbers and prints them in ascending order. What does it print?", ["1 2", "1 3", "2 3", "1 2 3"], "1 2",
"First a hash map counts each number: 1 appears 3 times, 2 twice and 3 once. A min-heap ordered by count keeps only k entries, so the least frequent is pushed out. The two left are 1 and 2.",
cs=r'''using System;
using System.Collections.Generic;
using System.Linq;

int[] a = { 1, 1, 1, 2, 2, 3 };
int k = 2;
var freq = new Dictionary<int, int>();
foreach (int x in a) freq[x] = freq.GetValueOrDefault(x) + 1;

var heap = new PriorityQueue<int, int>();
foreach (var (num, count) in freq) {
    heap.Enqueue(num, count);
    if (heap.Count > k) heap.Dequeue();
}
var top = new List<int>();
while (heap.Count > 0) top.Add(heap.Dequeue());
Console.WriteLine(string.Join(" ", top.OrderBy(x => x)));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {1, 1, 1, 2, 2, 3};
        int k = 2;
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : a) freq.merge(x, 1, Integer::sum);

        PriorityQueue<Integer> heap = new PriorityQueue<>((x, y) -> freq.get(x) - freq.get(y));
        for (int num : freq.keySet()) {
            heap.add(num);
            if (heap.size() > k) heap.poll();
        }
        List<Integer> top = new ArrayList<>(heap);
        Collections.sort(top);
        StringJoiner sj = new StringJoiner(" ");
        for (int v : top) sj.add(String.valueOf(v));
        System.out.println(sj);
    }
}''',
py=r'''import heapq

a = [1, 1, 1, 2, 2, 3]
k = 2
freq = {}
for x in a:
    freq[x] = freq.get(x, 0) + 1

heap = []
for num, count in freq.items():
    heapq.heappush(heap, (count, num))
    if len(heap) > k:
        heapq.heappop(heap)
print(*sorted(num for _, num in heap))''',
cpp=r'''#include <iostream>
#include <vector>
#include <queue>
#include <unordered_map>
#include <algorithm>
#include <functional>
using namespace std;

int main() {
    vector<int> a = {1, 1, 1, 2, 2, 3};
    int k = 2;
    unordered_map<int, int> freq;
    for (int x : a) freq[x]++;

    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> heap;
    for (auto& [num, count] : freq) {
        heap.push({count, num});
        if ((int)heap.size() > k) heap.pop();
    }
    vector<int> top;
    while (!heap.empty()) { top.push_back(heap.top().second); heap.pop(); }
    sort(top.begin(), top.end());
    for (size_t i = 0; i < top.size(); i++) cout << (i ? " " : "") << top[i];
    cout << endl;
}''')

add("Heap and top K", "Hard", "Joining two ropes costs the sum of their lengths. This joins all ropes at the lowest total cost. What does it print?", ["15", "29", "33", "38"], "29",
"Greedy with a min-heap: always join the two shortest ropes. 2+3 = 5 (cost 5), 4+5 = 9 (cost 9), 6+9 = 15 (cost 15). The total is 5 + 9 + 15 = 29. Joining in the given order would cost more.",
cs=r'''using System;
using System.Collections.Generic;

int[] ropes = { 4, 3, 2, 6 };
var heap = new PriorityQueue<int, int>();
foreach (int r in ropes) heap.Enqueue(r, r);
int cost = 0;
while (heap.Count > 1) {
    int joined = heap.Dequeue() + heap.Dequeue();
    cost += joined;
    heap.Enqueue(joined, joined);
}
Console.WriteLine(cost);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] ropes = {4, 3, 2, 6};
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int r : ropes) heap.add(r);
        int cost = 0;
        while (heap.size() > 1) {
            int joined = heap.poll() + heap.poll();
            cost += joined;
            heap.add(joined);
        }
        System.out.println(cost);
    }
}''',
py=r'''import heapq

heap = [4, 3, 2, 6]
heapq.heapify(heap)
cost = 0
while len(heap) > 1:
    joined = heapq.heappop(heap) + heapq.heappop(heap)
    cost += joined
    heapq.heappush(heap, joined)
print(cost)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <functional>
using namespace std;

int main() {
    priority_queue<int, vector<int>, greater<int>> heap;
    for (int r : {4, 3, 2, 6}) heap.push(r);
    int cost = 0;
    while (heap.size() > 1) {
        int a = heap.top(); heap.pop();
        int b = heap.top(); heap.pop();
        cost += a + b;
        heap.push(a + b);
    }
    cout << cost << endl;
}''')

# ---------------- 15. Two heaps ----------------
add("Two heaps", "Easy", "A median finder keeps a max-heap for the smaller half of the numbers and a min-heap for the larger half, with sizes that differ by at most 1. What are the costs of adding a number and of reading the median?",
["Add O(log n), median O(1)", "Add O(1), median O(log n)", "Add O(n), median O(1)", "Add O(log n), median O(log n)"], answer=0,
explanation="Adding pushes into one heap and may move one top element across to rebalance, which is O(log n). The median is the top of the bigger heap, or the average of both tops, which is O(1). Sorting on every query would be O(n log n).")

add("Two heaps", "Medium", "This adds 5, 15, 1, 3 and 8 to a two-heap median finder. What does it print?", ["3", "5", "8", "6"], "5",
"Each number goes into the low max-heap, its largest is moved to the high min-heap, and if high becomes bigger its smallest moves back. With 5 numbers, low holds 1, 3, 5 and its top 5 is the median. Sorted, the numbers are 1 3 5 8 15, so 5 is right. 6 is the average, not the median.",
cs=r'''using System;
using System.Collections.Generic;

var low = new PriorityQueue<int, int>(Comparer<int>.Create((a, b) => b - a)); // max-heap
var high = new PriorityQueue<int, int>();                                     // min-heap
foreach (int x in new[] { 5, 15, 1, 3, 8 }) {
    low.Enqueue(x, x);
    int top = low.Dequeue();
    high.Enqueue(top, top);
    if (high.Count > low.Count) {
        int m = high.Dequeue();
        low.Enqueue(m, m);
    }
}
Console.WriteLine(low.Peek());''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        PriorityQueue<Integer> low = new PriorityQueue<>(Collections.reverseOrder()); // max-heap
        PriorityQueue<Integer> high = new PriorityQueue<>();                          // min-heap
        for (int x : new int[]{5, 15, 1, 3, 8}) {
            low.add(x);
            high.add(low.poll());
            if (high.size() > low.size()) low.add(high.poll());
        }
        System.out.println(low.peek());
    }
}''',
py=r'''import heapq

low, high = [], []   # low is a max-heap (values stored negated), high is a min-heap
for x in [5, 15, 1, 3, 8]:
    heapq.heappush(low, -x)
    heapq.heappush(high, -heapq.heappop(low))
    if len(high) > len(low):
        heapq.heappush(low, -heapq.heappop(high))
print(-low[0])''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <functional>
using namespace std;

int main() {
    priority_queue<int> low;                                  // max-heap
    priority_queue<int, vector<int>, greater<int>> high;      // min-heap
    for (int x : {5, 15, 1, 3, 8}) {
        low.push(x);
        high.push(low.top()); low.pop();
        if (high.size() > low.size()) { low.push(high.top()); high.pop(); }
    }
    cout << low.top() << endl;
}''')

add("Two heaps", "Hard", "IPO: you start with capital 0 and may finish at most k = 2 projects. A project needs some capital to start and adds its profit. This picks projects to get the most capital. What does it print?", ["3", "4", "5", "6"], "4",
"One min-heap orders projects by the capital they need; a max-heap holds the profits of projects you can afford now. Round 1: only the project needing 0 is affordable, so take profit 1 (capital 1). Round 2: both remaining are affordable, so take profit 3. Final capital 0 + 1 + 3 = 4.",
cs=r'''using System;
using System.Collections.Generic;

int k = 2, w = 0;
int[] profits = { 1, 2, 3 }, capital = { 0, 1, 1 };
var byCapital = new PriorityQueue<int, int>();
for (int i = 0; i < profits.Length; i++) byCapital.Enqueue(i, capital[i]);
var byProfit = new PriorityQueue<int, int>(Comparer<int>.Create((a, b) => b - a));
for (int r = 0; r < k; r++) {
    while (byCapital.Count > 0 && capital[byCapital.Peek()] <= w) {
        int i = byCapital.Dequeue();
        byProfit.Enqueue(profits[i], profits[i]);
    }
    if (byProfit.Count == 0) break;
    w += byProfit.Dequeue();
}
Console.WriteLine(w);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int k = 2, w = 0;
        int[] profits = {1, 2, 3}, capital = {0, 1, 1};
        PriorityQueue<Integer> byCapital = new PriorityQueue<>((a, b) -> capital[a] - capital[b]);
        for (int i = 0; i < profits.length; i++) byCapital.add(i);
        PriorityQueue<Integer> byProfit = new PriorityQueue<>(Collections.reverseOrder());
        for (int r = 0; r < k; r++) {
            while (!byCapital.isEmpty() && capital[byCapital.peek()] <= w)
                byProfit.add(profits[byCapital.poll()]);
            if (byProfit.isEmpty()) break;
            w += byProfit.poll();
        }
        System.out.println(w);
    }
}''',
py=r'''import heapq

k, w = 2, 0
profits, capital = [1, 2, 3], [0, 1, 1]
by_capital = sorted(zip(capital, profits))
by_profit = []          # max-heap of profits (stored negated)
i = 0
for _ in range(k):
    while i < len(by_capital) and by_capital[i][0] <= w:
        heapq.heappush(by_profit, -by_capital[i][1])
        i += 1
    if not by_profit:
        break
    w += -heapq.heappop(by_profit)
print(w)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int k = 2, w = 0;
    vector<int> profits = {1, 2, 3}, capital = {0, 1, 1};
    vector<pair<int, int>> byCapital;
    for (size_t i = 0; i < profits.size(); i++) byCapital.push_back({capital[i], profits[i]});
    sort(byCapital.begin(), byCapital.end());
    priority_queue<int> byProfit;  // max-heap
    size_t i = 0;
    for (int r = 0; r < k; r++) {
        while (i < byCapital.size() && byCapital[i].first <= w) byProfit.push(byCapital[i++].second);
        if (byProfit.empty()) break;
        w += byProfit.top(); byProfit.pop();
    }
    cout << w << endl;
}''')

# ---------------- 16. K-way merge ----------------
add("K-way merge", "Easy", "You merge k sorted lists that hold N numbers in total, using a min-heap that always holds the current front of each list. What is the time complexity?",
["O(N log k)", "O(N log N)", "O(N · k)", "O(k log N)"], answer=0,
explanation="The heap never holds more than k items, so each push or pop costs O(log k). Every one of the N numbers is pushed and popped once, giving O(N log k). Joining everything and sorting would be O(N log N), and scanning all k fronts each time would be O(N · k).")

add("K-way merge", "Medium", "This merges three sorted arrays with a min-heap. What does it print?", ["1 1 2 3 4 4 5 6", "1 2 3 4 5 6", "1 4 5 1 3 4 2 6", "1 1 2 3 4 5 4 6"], "1 1 2 3 4 4 5 6",
"The heap stores (value, list, index) for the front of each list. Each time the smallest is popped and printed, the next number from the same list is pushed. Duplicates stay, so the result keeps both 1s and both 4s.",
cs=r'''using System;
using System.Collections.Generic;

int[][] lists = { new[] { 1, 4, 5 }, new[] { 1, 3, 4 }, new[] { 2, 6 } };
var heap = new PriorityQueue<(int list, int idx), int>();
for (int i = 0; i < lists.Length; i++) heap.Enqueue((i, 0), lists[i][0]);
var merged = new List<int>();
while (heap.Count > 0) {
    var (l, idx) = heap.Dequeue();
    merged.Add(lists[l][idx]);
    if (idx + 1 < lists[l].Length) heap.Enqueue((l, idx + 1), lists[l][idx + 1]);
}
Console.WriteLine(string.Join(" ", merged));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[][] lists = {{1, 4, 5}, {1, 3, 4}, {2, 6}};
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> a[0] - b[0]); // {value, list, index}
        for (int i = 0; i < lists.length; i++) heap.add(new int[]{lists[i][0], i, 0});
        StringJoiner sj = new StringJoiner(" ");
        while (!heap.isEmpty()) {
            int[] t = heap.poll();
            sj.add(String.valueOf(t[0]));
            int l = t[1], idx = t[2] + 1;
            if (idx < lists[l].length) heap.add(new int[]{lists[l][idx], l, idx});
        }
        System.out.println(sj);
    }
}''',
py=r'''import heapq

lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
heap = [(lst[0], i, 0) for i, lst in enumerate(lists)]
heapq.heapify(heap)
merged = []
while heap:
    val, l, idx = heapq.heappop(heap)
    merged.append(val)
    if idx + 1 < len(lists[l]):
        heapq.heappush(heap, (lists[l][idx + 1], l, idx + 1))
print(*merged)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <tuple>
#include <functional>
using namespace std;

int main() {
    vector<vector<int>> lists = {{1, 4, 5}, {1, 3, 4}, {2, 6}};
    priority_queue<tuple<int, int, int>, vector<tuple<int, int, int>>, greater<>> heap;
    for (int i = 0; i < (int)lists.size(); i++) heap.push({lists[i][0], i, 0});
    bool first = true;
    while (!heap.empty()) {
        auto [val, l, idx] = heap.top(); heap.pop();
        cout << (first ? "" : " ") << val; first = false;
        if (idx + 1 < (int)lists[l].size()) heap.push({lists[l][idx + 1], l, idx + 1});
    }
    cout << endl;
}''')

add("K-way merge", "Hard", "Every row and every column of the matrix is sorted. This finds the 8th smallest number. What does it print?", ["12", "13", "15", "11"], "13",
"Each row is treated as a sorted list. The heap starts with the first number of every row; each pop takes the next smallest and pushes the next number from that row. The order is 1, 5, 9, 10, 11, 12, 13, 13, so the 8th is 13 (the repeat counts).",
cs=r'''using System;
using System.Collections.Generic;

int[][] m = { new[] { 1, 5, 9 }, new[] { 10, 11, 13 }, new[] { 12, 13, 15 } };
int k = 8, n = m.Length;
var heap = new PriorityQueue<(int r, int c), int>();
for (int r = 0; r < n; r++) heap.Enqueue((r, 0), m[r][0]);
int ans = 0;
for (int i = 0; i < k; i++) {
    var (r, c) = heap.Dequeue();
    ans = m[r][c];
    if (c + 1 < n) heap.Enqueue((r, c + 1), m[r][c + 1]);
}
Console.WriteLine(ans);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[][] m = {{1, 5, 9}, {10, 11, 13}, {12, 13, 15}};
        int k = 8, n = m.length;
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> m[a[0]][a[1]] - m[b[0]][b[1]]);
        for (int r = 0; r < n; r++) heap.add(new int[]{r, 0});
        int ans = 0;
        for (int i = 0; i < k; i++) {
            int[] t = heap.poll();
            ans = m[t[0]][t[1]];
            if (t[1] + 1 < n) heap.add(new int[]{t[0], t[1] + 1});
        }
        System.out.println(ans);
    }
}''',
py=r'''import heapq

m = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
k, n = 8, len(m)
heap = [(m[r][0], r, 0) for r in range(n)]
heapq.heapify(heap)
for _ in range(k):
    ans, r, c = heapq.heappop(heap)
    if c + 1 < n:
        heapq.heappush(heap, (m[r][c + 1], r, c + 1))
print(ans)''',
cpp=r'''#include <iostream>
#include <queue>
#include <vector>
#include <tuple>
#include <functional>
using namespace std;

int main() {
    vector<vector<int>> m = {{1, 5, 9}, {10, 11, 13}, {12, 13, 15}};
    int k = 8, n = m.size(), ans = 0;
    priority_queue<tuple<int, int, int>, vector<tuple<int, int, int>>, greater<>> heap;
    for (int r = 0; r < n; r++) heap.push({m[r][0], r, 0});
    for (int i = 0; i < k; i++) {
        auto [val, r, c] = heap.top(); heap.pop();
        ans = val;
        if (c + 1 < n) heap.push({m[r][c + 1], r, c + 1});
    }
    cout << ans << endl;
}''')
