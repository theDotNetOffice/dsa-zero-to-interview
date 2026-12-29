from base import add

# ---------------- 17. Backtracking ----------------
add("Backtracking", "Easy", "This builds every ordering of the letters in \"abc\" by choosing, going deeper and then un-choosing. What does it print?", ["3", "6", "9", "27"], "6",
"At each level it picks any letter not used yet, goes one level deeper, then marks it unused again (the backtrack step). 3 choices × 2 × 1 = 3! = 6 orderings. 27 would be the count if letters could repeat.",
cs=r'''using System;

string s = "abc";
bool[] used = new bool[s.Length];
int count = 0;
void Build(int depth) {
    if (depth == s.Length) { count++; return; }
    for (int i = 0; i < s.Length; i++) {
        if (used[i]) continue;
        used[i] = true;
        Build(depth + 1);
        used[i] = false;
    }
}
Build(0);
Console.WriteLine(count);''',
java=r'''public class Main {
    static String s = "abc";
    static boolean[] used = new boolean[s.length()];
    static int count = 0;
    static void build(int depth) {
        if (depth == s.length()) { count++; return; }
        for (int i = 0; i < s.length(); i++) {
            if (used[i]) continue;
            used[i] = true;
            build(depth + 1);
            used[i] = false;
        }
    }
    public static void main(String[] args) {
        build(0);
        System.out.println(count);
    }
}''',
py=r'''s = "abc"
used = [False] * len(s)
count = 0

def build(depth):
    global count
    if depth == len(s):
        count += 1
        return
    for i in range(len(s)):
        if used[i]:
            continue
        used[i] = True
        build(depth + 1)
        used[i] = False

build(0)
print(count)''',
cpp=r'''#include <iostream>
#include <string>
#include <vector>
using namespace std;

string s = "abc";
vector<bool> used(s.size(), false);
int countAll = 0;
void build(int depth) {
    if (depth == (int)s.size()) { countAll++; return; }
    for (int i = 0; i < (int)s.size(); i++) {
        if (used[i]) continue;
        used[i] = true;
        build(depth + 1);
        used[i] = false;
    }
}
int main() {
    build(0);
    cout << countAll << endl;
}''')

add("Backtracking", "Medium", "Combination Sum: each number can be used any number of times. This counts the combinations of [2, 3, 6, 7] that add up to 7. What does it print?", ["1", "2", "3", "4"], "2",
"Passing start = i (not i + 1) lets a number be reused, and never going back to earlier numbers stops the same set being counted twice in another order. The combinations are [7] and [2, 2, 3]. Branches stop early once the remainder goes below 0.",
cs=r'''using System;

int[] nums = { 2, 3, 6, 7 };
int Count(int start, int remain) {
    if (remain == 0) return 1;
    if (remain < 0) return 0;
    int total = 0;
    for (int i = start; i < nums.Length; i++)
        total += Count(i, remain - nums[i]);
    return total;
}
Console.WriteLine(Count(0, 7));''',
java=r'''public class Main {
    static int[] nums = {2, 3, 6, 7};
    static int count(int start, int remain) {
        if (remain == 0) return 1;
        if (remain < 0) return 0;
        int total = 0;
        for (int i = start; i < nums.length; i++)
            total += count(i, remain - nums[i]);
        return total;
    }
    public static void main(String[] args) {
        System.out.println(count(0, 7));
    }
}''',
py=r'''nums = [2, 3, 6, 7]

def count(start, remain):
    if remain == 0:
        return 1
    if remain < 0:
        return 0
    return sum(count(i, remain - nums[i]) for i in range(start, len(nums)))

print(count(0, 7))''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

vector<int> nums = {2, 3, 6, 7};
int countWays(int start, int remain) {
    if (remain == 0) return 1;
    if (remain < 0) return 0;
    int total = 0;
    for (int i = start; i < (int)nums.size(); i++)
        total += countWays(i, remain - nums[i]);
    return total;
}
int main() {
    cout << countWays(0, 7) << endl;
}''')

add("Backtracking", "Hard", "N-Queens: place 6 queens on a 6 × 6 board so that no two attack each other. This counts the ways. What does it print?", ["1", "4", "6", "10"], "4",
"One queen is placed per row. Three sets remember which columns and which diagonals (row - col and row + col) are taken, so each check is O(1). Bad branches are cut at once. A 6 × 6 board has exactly 4 solutions (an 8 × 8 board has 92).",
cs=r'''using System;
using System.Collections.Generic;

int n = 6, solutions = 0;
var cols = new HashSet<int>(); var d1 = new HashSet<int>(); var d2 = new HashSet<int>();
void Place(int row) {
    if (row == n) { solutions++; return; }
    for (int c = 0; c < n; c++) {
        if (cols.Contains(c) || d1.Contains(row - c) || d2.Contains(row + c)) continue;
        cols.Add(c); d1.Add(row - c); d2.Add(row + c);
        Place(row + 1);
        cols.Remove(c); d1.Remove(row - c); d2.Remove(row + c);
    }
}
Place(0);
Console.WriteLine(solutions);''',
java=r'''import java.util.*;

public class Main {
    static int n = 6, solutions = 0;
    static Set<Integer> cols = new HashSet<>(), d1 = new HashSet<>(), d2 = new HashSet<>();
    static void place(int row) {
        if (row == n) { solutions++; return; }
        for (int c = 0; c < n; c++) {
            if (cols.contains(c) || d1.contains(row - c) || d2.contains(row + c)) continue;
            cols.add(c); d1.add(row - c); d2.add(row + c);
            place(row + 1);
            cols.remove(c); d1.remove(row - c); d2.remove(row + c);
        }
    }
    public static void main(String[] args) {
        place(0);
        System.out.println(solutions);
    }
}''',
py=r'''n, solutions = 6, 0
cols, d1, d2 = set(), set(), set()

def place(row):
    global solutions
    if row == n:
        solutions += 1
        return
    for c in range(n):
        if c in cols or row - c in d1 or row + c in d2:
            continue
        cols.add(c); d1.add(row - c); d2.add(row + c)
        place(row + 1)
        cols.remove(c); d1.remove(row - c); d2.remove(row + c)

place(0)
print(solutions)''',
cpp=r'''#include <iostream>
#include <unordered_set>
using namespace std;

int n = 6, solutions = 0;
unordered_set<int> cols, d1, d2;
void place(int row) {
    if (row == n) { solutions++; return; }
    for (int c = 0; c < n; c++) {
        if (cols.count(c) || d1.count(row - c) || d2.count(row + c)) continue;
        cols.insert(c); d1.insert(row - c); d2.insert(row + c);
        place(row + 1);
        cols.erase(c); d1.erase(row - c); d2.erase(row + c);
    }
}
int main() {
    place(0);
    cout << solutions << endl;
}''')

# ---------------- 18. Graph search ----------------
add("Graph search", "Easy", "This counts islands (groups of 1s joined up, down, left or right). What does it print?", ["2", "3", "4", "5"], "3",
"Each time the loop finds an unvisited 1 it counts a new island, then a depth-first search sinks the whole island (turns its cells to 0) so it is not counted again. The groups are the top-left square, the middle cell and the bottom-right pair: 3. Time O(rows × cols).",
cs=r'''using System;

char[][] g = {
    "11000".ToCharArray(),
    "11000".ToCharArray(),
    "00100".ToCharArray(),
    "00011".ToCharArray()
};
void Sink(int r, int c) {
    if (r < 0 || c < 0 || r >= g.Length || c >= g[0].Length || g[r][c] != '1') return;
    g[r][c] = '0';
    Sink(r + 1, c); Sink(r - 1, c); Sink(r, c + 1); Sink(r, c - 1);
}
int islands = 0;
for (int r = 0; r < g.Length; r++)
    for (int c = 0; c < g[0].Length; c++)
        if (g[r][c] == '1') { islands++; Sink(r, c); }
Console.WriteLine(islands);''',
java=r'''public class Main {
    static char[][] g = {
        "11000".toCharArray(),
        "11000".toCharArray(),
        "00100".toCharArray(),
        "00011".toCharArray()
    };
    static void sink(int r, int c) {
        if (r < 0 || c < 0 || r >= g.length || c >= g[0].length || g[r][c] != '1') return;
        g[r][c] = '0';
        sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1);
    }
    public static void main(String[] args) {
        int islands = 0;
        for (int r = 0; r < g.length; r++)
            for (int c = 0; c < g[0].length; c++)
                if (g[r][c] == '1') { islands++; sink(r, c); }
        System.out.println(islands);
    }
}''',
py=r'''g = [list("11000"), list("11000"), list("00100"), list("00011")]

def sink(r, c):
    if r < 0 or c < 0 or r >= len(g) or c >= len(g[0]) or g[r][c] != "1":
        return
    g[r][c] = "0"
    sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1)

islands = 0
for r in range(len(g)):
    for c in range(len(g[0])):
        if g[r][c] == "1":
            islands += 1
            sink(r, c)
print(islands)''',
cpp=r'''#include <iostream>
#include <vector>
#include <string>
using namespace std;

vector<string> g = {"11000", "11000", "00100", "00011"};
void sink(int r, int c) {
    if (r < 0 || c < 0 || r >= (int)g.size() || c >= (int)g[0].size() || g[r][c] != '1') return;
    g[r][c] = '0';
    sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1);
}
int main() {
    int islands = 0;
    for (int r = 0; r < (int)g.size(); r++)
        for (int c = 0; c < (int)g[0].size(); c++)
            if (g[r][c] == '1') { islands++; sink(r, c); }
    cout << islands << endl;
}''')

add("Graph search", "Medium", "The graph has edges 0-1, 0-2, 1-3, 2-3, 3-4, 4-5 (both directions). This runs breadth-first search from 0. What does it print?", ["3", "4", "5", "6"], "4",
"BFS visits nodes in rings by distance, so the first time a node is reached is by a shortest path (when edges have no weights). One shortest path is 0 → 1 → 3 → 4 → 5, which is 4 edges. DFS would not guarantee the shortest path.",
cs=r'''using System;
using System.Collections.Generic;

int n = 6;
int[][] edges = { new[] { 0, 1 }, new[] { 0, 2 }, new[] { 1, 3 }, new[] { 2, 3 }, new[] { 3, 4 }, new[] { 4, 5 } };
var adj = new List<int>[n];
for (int i = 0; i < n; i++) adj[i] = new List<int>();
foreach (var e in edges) { adj[e[0]].Add(e[1]); adj[e[1]].Add(e[0]); }

int[] dist = new int[n];
Array.Fill(dist, -1);
dist[0] = 0;
var q = new Queue<int>();
q.Enqueue(0);
while (q.Count > 0) {
    int u = q.Dequeue();
    foreach (int v in adj[u])
        if (dist[v] == -1) { dist[v] = dist[u] + 1; q.Enqueue(v); }
}
Console.WriteLine(dist[5]);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int n = 6;
        int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 3}, {3, 4}, {4, 5}};
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }

        int[] dist = new int[n];
        Arrays.fill(dist, -1);
        dist[0] = 0;
        Queue<Integer> q = new ArrayDeque<>();
        q.add(0);
        while (!q.isEmpty()) {
            int u = q.poll();
            for (int v : adj.get(u))
                if (dist[v] == -1) { dist[v] = dist[u] + 1; q.add(v); }
        }
        System.out.println(dist[5]);
    }
}''',
py=r'''from collections import deque

n = 6
edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
adj = [[] for _ in range(n)]
for a, b in edges:
    adj[a].append(b)
    adj[b].append(a)

dist = [-1] * n
dist[0] = 0
q = deque([0])
while q:
    u = q.popleft()
    for v in adj[u]:
        if dist[v] == -1:
            dist[v] = dist[u] + 1
            q.append(v)
print(dist[5])''',
cpp=r'''#include <iostream>
#include <vector>
#include <queue>
using namespace std;

int main() {
    int n = 6;
    vector<pair<int, int>> edges = {{0, 1}, {0, 2}, {1, 3}, {2, 3}, {3, 4}, {4, 5}};
    vector<vector<int>> adj(n);
    for (auto [a, b] : edges) { adj[a].push_back(b); adj[b].push_back(a); }

    vector<int> dist(n, -1);
    dist[0] = 0;
    queue<int> q;
    q.push(0);
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : adj[u])
            if (dist[v] == -1) { dist[v] = dist[u] + 1; q.push(v); }
    }
    cout << dist[5] << endl;
}''')

add("Graph search", "Hard", "Rotting oranges: 2 is rotten, 1 is fresh, 0 is empty. Each minute, rotten oranges rot their fresh neighbours. This prints the minutes until none are fresh (-1 if that never happens). What does it print?", ["3", "4", "5", "-1"], "4",
"This is multi-source BFS: all rotten oranges go into the queue at the start, and each round of the queue is one minute. The rot spreads from the top-left corner and reaches the bottom-right orange after 4 rounds. If any fresh orange were cut off, the answer would be -1.",
cs=r'''using System;
using System.Collections.Generic;

int[][] g = { new[] { 2, 1, 1 }, new[] { 1, 1, 0 }, new[] { 0, 1, 1 } };
int rows = g.Length, cols = g[0].Length, fresh = 0, minutes = 0;
var q = new Queue<(int, int)>();
for (int r = 0; r < rows; r++)
    for (int c = 0; c < cols; c++) {
        if (g[r][c] == 2) q.Enqueue((r, c));
        if (g[r][c] == 1) fresh++;
    }
int[] dr = { 1, -1, 0, 0 }, dc = { 0, 0, 1, -1 };
while (q.Count > 0 && fresh > 0) {
    for (int size = q.Count; size > 0; size--) {
        var (r, c) = q.Dequeue();
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nc < 0 || nr >= rows || nc >= cols || g[nr][nc] != 1) continue;
            g[nr][nc] = 2; fresh--;
            q.Enqueue((nr, nc));
        }
    }
    minutes++;
}
Console.WriteLine(fresh == 0 ? minutes : -1);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[][] g = {{2, 1, 1}, {1, 1, 0}, {0, 1, 1}};
        int rows = g.length, cols = g[0].length, fresh = 0, minutes = 0;
        Queue<int[]> q = new ArrayDeque<>();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) {
                if (g[r][c] == 2) q.add(new int[]{r, c});
                if (g[r][c] == 1) fresh++;
            }
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (!q.isEmpty() && fresh > 0) {
            for (int size = q.size(); size > 0; size--) {
                int[] cell = q.poll();
                for (int d = 0; d < 4; d++) {
                    int nr = cell[0] + dr[d], nc = cell[1] + dc[d];
                    if (nr < 0 || nc < 0 || nr >= rows || nc >= cols || g[nr][nc] != 1) continue;
                    g[nr][nc] = 2; fresh--;
                    q.add(new int[]{nr, nc});
                }
            }
            minutes++;
        }
        System.out.println(fresh == 0 ? minutes : -1);
    }
}''',
py=r'''from collections import deque

g = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
rows, cols = len(g), len(g[0])
q = deque((r, c) for r in range(rows) for c in range(cols) if g[r][c] == 2)
fresh = sum(row.count(1) for row in g)
minutes = 0
while q and fresh > 0:
    for _ in range(len(q)):
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and g[nr][nc] == 1:
                g[nr][nc] = 2
                fresh -= 1
                q.append((nr, nc))
    minutes += 1
print(minutes if fresh == 0 else -1)''',
cpp=r'''#include <iostream>
#include <vector>
#include <queue>
using namespace std;

int main() {
    vector<vector<int>> g = {{2, 1, 1}, {1, 1, 0}, {0, 1, 1}};
    int rows = g.size(), cols = g[0].size(), fresh = 0, minutes = 0;
    queue<pair<int, int>> q;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) {
            if (g[r][c] == 2) q.push({r, c});
            if (g[r][c] == 1) fresh++;
        }
    int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
    while (!q.empty() && fresh > 0) {
        for (int size = q.size(); size > 0; size--) {
            auto [r, c] = q.front(); q.pop();
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nc < 0 || nr >= rows || nc >= cols || g[nr][nc] != 1) continue;
                g[nr][nc] = 2; fresh--;
                q.push({nr, nc});
            }
        }
        minutes++;
    }
    cout << (fresh == 0 ? minutes : -1) << endl;
}''')

# ---------------- 19. Topological sort ----------------
add("Topological sort", "Easy", "You run Kahn's algorithm (repeatedly remove nodes with no incoming edges) on a directed graph with n nodes, but it outputs fewer than n nodes. What does that tell you?",
["The graph has a cycle", "The graph is not connected", "The graph has more than one valid order", "The input edges were not sorted"], answer=0,
explanation="Nodes inside a cycle always keep at least one incoming edge from another node in the cycle, so they never reach in-degree 0 and are never output. That is how Course Schedule questions detect that the courses cannot all be finished. A graph that is not connected can still be fully ordered.")

add("Topological sort", "Medium", "There are 4 courses. [1, 0] means course 0 must be taken before course 1. This uses Kahn's algorithm. What does it print?", ["0 1 2 3", "3 1 2 0", "0 2 1 3", "0 1 3 2"], "0 1 2 3",
"Course 0 has no prerequisites, so it starts the queue. Taking it frees 1 and 2 (in the order their edges were added), and once both are done 3 is free. Note that 0 2 1 3 is also a valid order; this code prints 0 1 2 3 because of the order the edges were stored. 0 1 3 2 is wrong because 3 needs 2 first.",
cs=r'''using System;
using System.Collections.Generic;

int n = 4;
int[][] pre = { new[] { 1, 0 }, new[] { 2, 0 }, new[] { 3, 1 }, new[] { 3, 2 } };
var adj = new List<int>[n];
for (int i = 0; i < n; i++) adj[i] = new List<int>();
int[] indeg = new int[n];
foreach (var p in pre) { adj[p[1]].Add(p[0]); indeg[p[0]]++; }

var q = new Queue<int>();
for (int i = 0; i < n; i++) if (indeg[i] == 0) q.Enqueue(i);
var order = new List<int>();
while (q.Count > 0) {
    int u = q.Dequeue();
    order.Add(u);
    foreach (int v in adj[u]) if (--indeg[v] == 0) q.Enqueue(v);
}
Console.WriteLine(string.Join(" ", order));''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int n = 4;
        int[][] pre = {{1, 0}, {2, 0}, {3, 1}, {3, 2}};
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] indeg = new int[n];
        for (int[] p : pre) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }

        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (indeg[i] == 0) q.add(i);
        StringJoiner order = new StringJoiner(" ");
        while (!q.isEmpty()) {
            int u = q.poll();
            order.add(String.valueOf(u));
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        System.out.println(order);
    }
}''',
py=r'''from collections import deque

n = 4
pre = [[1, 0], [2, 0], [3, 1], [3, 2]]
adj = [[] for _ in range(n)]
indeg = [0] * n
for course, need in pre:
    adj[need].append(course)
    indeg[course] += 1

q = deque(i for i in range(n) if indeg[i] == 0)
order = []
while q:
    u = q.popleft()
    order.append(u)
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)
print(*order)''',
cpp=r'''#include <iostream>
#include <vector>
#include <queue>
using namespace std;

int main() {
    int n = 4;
    vector<pair<int, int>> pre = {{1, 0}, {2, 0}, {3, 1}, {3, 2}};
    vector<vector<int>> adj(n);
    vector<int> indeg(n, 0);
    for (auto [course, need] : pre) { adj[need].push_back(course); indeg[course]++; }

    queue<int> q;
    for (int i = 0; i < n; i++) if (indeg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        order.push_back(u);
        for (int v : adj[u]) if (--indeg[v] == 0) q.push(v);
    }
    for (size_t i = 0; i < order.size(); i++) cout << (i ? " " : "") << order[i];
    cout << endl;
}''')

add("Topological sort", "Hard", "Alien Dictionary: the words are sorted in an unknown alphabet. This works out the letter order. What does it print?", ["wertf", "wetrf", "werft", "ewrtf"], "wertf",
"Each pair of neighbouring words gives one rule from their first different letter: wrt/wrf gives t < f, wrf/er gives w < e, er/ett gives r < t, ett/rftt gives e < r. Topological sort of those rules gives w, e, r, t, f. This is a well-known Google, Facebook and Airbnb question.",
cs=r'''using System;
using System.Collections.Generic;
using System.Linq;

string[] words = { "wrt", "wrf", "er", "ett", "rftt" };
var letters = new List<char>();
foreach (var w in words) foreach (char c in w) if (!letters.Contains(c)) letters.Add(c);
var adj = letters.ToDictionary(c => c, c => new List<char>());
var indeg = letters.ToDictionary(c => c, c => 0);
for (int i = 0; i + 1 < words.Length; i++) {
    string a = words[i], b = words[i + 1];
    for (int j = 0; j < Math.Min(a.Length, b.Length); j++)
        if (a[j] != b[j]) {
            if (!adj[a[j]].Contains(b[j])) { adj[a[j]].Add(b[j]); indeg[b[j]]++; }
            break;
        }
}
var q = new Queue<char>(letters.Where(c => indeg[c] == 0));
var order = "";
while (q.Count > 0) {
    char c = q.Dequeue();
    order += c;
    foreach (char nxt in adj[c]) if (--indeg[nxt] == 0) q.Enqueue(nxt);
}
Console.WriteLine(order.Length == letters.Count ? order : "");''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        String[] words = {"wrt", "wrf", "er", "ett", "rftt"};
        Map<Character, List<Character>> adj = new LinkedHashMap<>();
        Map<Character, Integer> indeg = new HashMap<>();
        for (String w : words) for (char c : w.toCharArray()) { adj.putIfAbsent(c, new ArrayList<>()); indeg.putIfAbsent(c, 0); }
        for (int i = 0; i + 1 < words.length; i++) {
            String a = words[i], b = words[i + 1];
            for (int j = 0; j < Math.min(a.length(), b.length()); j++)
                if (a.charAt(j) != b.charAt(j)) {
                    if (!adj.get(a.charAt(j)).contains(b.charAt(j))) {
                        adj.get(a.charAt(j)).add(b.charAt(j));
                        indeg.merge(b.charAt(j), 1, Integer::sum);
                    }
                    break;
                }
        }
        Queue<Character> q = new ArrayDeque<>();
        for (char c : adj.keySet()) if (indeg.get(c) == 0) q.add(c);
        StringBuilder order = new StringBuilder();
        while (!q.isEmpty()) {
            char c = q.poll();
            order.append(c);
            for (char nxt : adj.get(c)) if (indeg.merge(nxt, -1, Integer::sum) == 0) q.add(nxt);
        }
        System.out.println(order.length() == adj.size() ? order.toString() : "");
    }
}''',
py=r'''from collections import deque

words = ["wrt", "wrf", "er", "ett", "rftt"]
adj = {c: [] for w in words for c in w}      # dict keeps first-seen order
indeg = {c: 0 for c in adj}
for a, b in zip(words, words[1:]):
    for x, y in zip(a, b):
        if x != y:
            if y not in adj[x]:
                adj[x].append(y)
                indeg[y] += 1
            break

q = deque(c for c in adj if indeg[c] == 0)
order = ""
while q:
    c = q.popleft()
    order += c
    for nxt in adj[c]:
        indeg[nxt] -= 1
        if indeg[nxt] == 0:
            q.append(nxt)
print(order if len(order) == len(adj) else "")''',
cpp=r'''#include <iostream>
#include <string>
#include <vector>
#include <map>
#include <queue>
#include <algorithm>
using namespace std;

int main() {
    vector<string> words = {"wrt", "wrf", "er", "ett", "rftt"};
    vector<char> letters;
    map<char, vector<char>> adj;
    map<char, int> indeg;
    for (auto& w : words)
        for (char c : w)
            if (find(letters.begin(), letters.end(), c) == letters.end()) { letters.push_back(c); indeg[c] = 0; }
    for (size_t i = 0; i + 1 < words.size(); i++) {
        const string &a = words[i], &b = words[i + 1];
        for (size_t j = 0; j < min(a.size(), b.size()); j++)
            if (a[j] != b[j]) {
                auto& out = adj[a[j]];
                if (find(out.begin(), out.end(), b[j]) == out.end()) { out.push_back(b[j]); indeg[b[j]]++; }
                break;
            }
    }
    queue<char> q;
    for (char c : letters) if (indeg[c] == 0) q.push(c);
    string order;
    while (!q.empty()) {
        char c = q.front(); q.pop();
        order += c;
        for (char nxt : adj[c]) if (--indeg[nxt] == 0) q.push(nxt);
    }
    cout << (order.size() == letters.size() ? order : "") << endl;
}''')

# ---------------- 20. Union find ----------------
add("Union find", "Easy", "A union-find (disjoint set) uses both path compression and union by rank. What is the cost of each find or union, averaged over many operations?",
["Almost O(1) — O(α(n)), where α grows extremely slowly", "O(log n)", "O(n)", "O(1) in the worst case for every single call"], answer=0,
explanation="With both tricks the amortized cost is O(α(n)), the inverse Ackermann function, which stays at 4 or less for any real input size. With only one of the tricks it is O(log n). A single call can still be slower; the bound is an average over a sequence of operations.")

add("Union find", "Medium", "There are 5 nodes and the edges are 0-1, 1-2 and 3-4. This counts connected groups with union-find. What does it print?", ["1", "2", "3", "5"], "2",
"It starts with 5 groups. Every union that joins two different roots lowers the count by 1. All three edges join different groups, so 5 - 3 = 2: the groups are {0, 1, 2} and {3, 4}.",
cs=r'''using System;

int n = 5, groups = n;
int[] parent = new int[n];
for (int i = 0; i < n; i++) parent[i] = i;
int Find(int x) => parent[x] == x ? x : parent[x] = Find(parent[x]);

int[][] edges = { new[] { 0, 1 }, new[] { 1, 2 }, new[] { 3, 4 } };
foreach (var e in edges) {
    int a = Find(e[0]), b = Find(e[1]);
    if (a != b) { parent[a] = b; groups--; }
}
Console.WriteLine(groups);''',
java=r'''public class Main {
    static int[] parent;
    static int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }
    public static void main(String[] args) {
        int n = 5, groups = n;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int[][] edges = {{0, 1}, {1, 2}, {3, 4}};
        for (int[] e : edges) {
            int a = find(e[0]), b = find(e[1]);
            if (a != b) { parent[a] = b; groups--; }
        }
        System.out.println(groups);
    }
}''',
py=r'''n = 5
parent = list(range(n))

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

groups = n
for u, v in [(0, 1), (1, 2), (3, 4)]:
    a, b = find(u), find(v)
    if a != b:
        parent[a] = b
        groups -= 1
print(groups)''',
cpp=r'''#include <iostream>
#include <vector>
#include <numeric>
using namespace std;

vector<int> parent;
int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
int main() {
    int n = 5, groups = n;
    parent.resize(n);
    iota(parent.begin(), parent.end(), 0);
    vector<pair<int, int>> edges = {{0, 1}, {1, 2}, {3, 4}};
    for (auto [u, v] : edges) {
        int a = find(u), b = find(v);
        if (a != b) { parent[a] = b; groups--; }
    }
    cout << groups << endl;
}''')

add("Union find", "Hard", "Redundant Connection: a tree had one extra edge added. This finds the edge that closes a cycle. What does it print?", ["1 2", "3 4", "1 4", "1 5"], "1 4",
"Edges are added one by one. 1-2, 2-3 and 3-4 join different groups. For 1-4, both ends already have the same root, so this edge closes the cycle 1-2-3-4-1 and is returned. Edge 1-5 is never reached.",
cs=r'''using System;

int[][] edges = { new[] { 1, 2 }, new[] { 2, 3 }, new[] { 3, 4 }, new[] { 1, 4 }, new[] { 1, 5 } };
int[] parent = new int[edges.Length + 1];
for (int i = 0; i < parent.Length; i++) parent[i] = i;
int Find(int x) => parent[x] == x ? x : parent[x] = Find(parent[x]);

foreach (var e in edges) {
    int a = Find(e[0]), b = Find(e[1]);
    if (a == b) { Console.WriteLine($"{e[0]} {e[1]}"); break; }
    parent[a] = b;
}''',
java=r'''public class Main {
    static int[] parent;
    static int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }
    public static void main(String[] args) {
        int[][] edges = {{1, 2}, {2, 3}, {3, 4}, {1, 4}, {1, 5}};
        parent = new int[edges.length + 1];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        for (int[] e : edges) {
            int a = find(e[0]), b = find(e[1]);
            if (a == b) { System.out.println(e[0] + " " + e[1]); break; }
            parent[a] = b;
        }
    }
}''',
py=r'''edges = [(1, 2), (2, 3), (3, 4), (1, 4), (1, 5)]
parent = list(range(len(edges) + 1))

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

for u, v in edges:
    a, b = find(u), find(v)
    if a == b:
        print(u, v)
        break
    parent[a] = b''',
cpp=r'''#include <iostream>
#include <vector>
#include <numeric>
using namespace std;

vector<int> parent;
int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
int main() {
    vector<pair<int, int>> edges = {{1, 2}, {2, 3}, {3, 4}, {1, 4}, {1, 5}};
    parent.resize(edges.size() + 1);
    iota(parent.begin(), parent.end(), 0);
    for (auto [u, v] : edges) {
        int a = find(u), b = find(v);
        if (a == b) { cout << u << " " << v << endl; break; }
        parent[a] = b;
    }
}''')

# ---------------- 21. Greedy ----------------
add("Greedy", "Easy", "Children have greed values g and cookies have sizes s. A child is happy if their cookie is at least their greed. This counts happy children. What does it print?", ["0", "1", "2", "3"], "1",
"Both arrays are sorted and the smallest cookie that fits goes to the least greedy child. The first cookie (1) satisfies the child with greed 1. The second cookie (1) is too small for greed 2 or 3. So only 1 child is happy.",
cs=r'''using System;

int[] g = { 1, 2, 3 }, s = { 1, 1 };
Array.Sort(g);
Array.Sort(s);
int child = 0;
for (int c = 0; c < s.Length && child < g.Length; c++)
    if (s[c] >= g[child]) child++;
Console.WriteLine(child);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] g = {1, 2, 3}, s = {1, 1};
        Arrays.sort(g);
        Arrays.sort(s);
        int child = 0;
        for (int c = 0; c < s.length && child < g.length; c++)
            if (s[c] >= g[child]) child++;
        System.out.println(child);
    }
}''',
py=r'''g, s = sorted([1, 2, 3]), sorted([1, 1])
child = 0
for cookie in s:
    if child < len(g) and cookie >= g[child]:
        child += 1
print(child)''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<int> g = {1, 2, 3}, s = {1, 1};
    sort(g.begin(), g.end());
    sort(s.begin(), s.end());
    size_t child = 0;
    for (size_t c = 0; c < s.size() && child < g.size(); c++)
        if (s[c] >= g[child]) child++;
    cout << child << endl;
}''')

add("Greedy", "Medium", "Jump Game II: a[i] is the longest jump allowed from position i. This finds the fewest jumps to reach the last position. What does it print?", ["1", "2", "3", "4"], "2",
"It is like BFS by ranges: end is the edge of what the current number of jumps can reach, and far is the furthest the next jump can reach. When i reaches end, one more jump is needed. Jump from 0 to 1, then from 1 to 4: 2 jumps, in O(n).",
cs=r'''using System;

int[] a = { 2, 3, 1, 1, 4 };
int jumps = 0, end = 0, far = 0;
for (int i = 0; i < a.Length - 1; i++) {
    far = Math.Max(far, i + a[i]);
    if (i == end) { jumps++; end = far; }
}
Console.WriteLine(jumps);''',
java=r'''public class Main {
    public static void main(String[] args) {
        int[] a = {2, 3, 1, 1, 4};
        int jumps = 0, end = 0, far = 0;
        for (int i = 0; i < a.length - 1; i++) {
            far = Math.max(far, i + a[i]);
            if (i == end) { jumps++; end = far; }
        }
        System.out.println(jumps);
    }
}''',
py=r'''a = [2, 3, 1, 1, 4]
jumps = end = far = 0
for i in range(len(a) - 1):
    far = max(far, i + a[i])
    if i == end:
        jumps += 1
        end = far
print(jumps)''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<int> a = {2, 3, 1, 1, 4};
    int jumps = 0, end = 0, far = 0;
    for (int i = 0; i + 1 < (int)a.size(); i++) {
        far = max(far, i + a[i]);
        if (i == end) { jumps++; end = far; }
    }
    cout << jumps << endl;
}''')

add("Greedy", "Hard", "Gas Station: a car goes round a circle of stations. gas[i] is fuel you get at station i and cost[i] is fuel to reach the next one. This finds the station to start from (-1 if none works). What does it print?", ["0", "3", "4", "-1"], "3",
"If total gas is less than total cost, no start works. Otherwise, whenever the tank goes below 0, no station from the current start up to here can be the answer, so the start moves to the next station. The tank goes negative at 0, 1 and 2, so the answer is 3, found in one pass.",
cs=r'''using System;

int[] gas = { 1, 2, 3, 4, 5 }, cost = { 3, 4, 5, 1, 2 };
int total = 0, tank = 0, start = 0;
for (int i = 0; i < gas.Length; i++) {
    total += gas[i] - cost[i];
    tank += gas[i] - cost[i];
    if (tank < 0) { start = i + 1; tank = 0; }
}
Console.WriteLine(total >= 0 ? start : -1);''',
java=r'''public class Main {
    public static void main(String[] args) {
        int[] gas = {1, 2, 3, 4, 5}, cost = {3, 4, 5, 1, 2};
        int total = 0, tank = 0, start = 0;
        for (int i = 0; i < gas.length; i++) {
            total += gas[i] - cost[i];
            tank += gas[i] - cost[i];
            if (tank < 0) { start = i + 1; tank = 0; }
        }
        System.out.println(total >= 0 ? start : -1);
    }
}''',
py=r'''gas, cost = [1, 2, 3, 4, 5], [3, 4, 5, 1, 2]
total = tank = start = 0
for i in range(len(gas)):
    total += gas[i] - cost[i]
    tank += gas[i] - cost[i]
    if tank < 0:
        start, tank = i + 1, 0
print(start if total >= 0 else -1)''',
cpp=r'''#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> gas = {1, 2, 3, 4, 5}, cost = {3, 4, 5, 1, 2};
    int total = 0, tank = 0, start = 0;
    for (int i = 0; i < (int)gas.size(); i++) {
        total += gas[i] - cost[i];
        tank += gas[i] - cost[i];
        if (tank < 0) { start = i + 1; tank = 0; }
    }
    cout << (total >= 0 ? start : -1) << endl;
}''')

# ---------------- 22. Dynamic programming ----------------
add("Dynamic programming", "Easy", "You climb 5 stairs, taking 1 or 2 steps at a time. This counts the ways. What does it print?", ["5", "8", "13", "10"], "8",
"The ways to reach stair i are the ways to reach i-1 (then 1 step) plus the ways to reach i-2 (then 2 steps), which is the Fibonacci pattern. From 1 and 2 ways for stairs 1 and 2: 3, 5, 8. Only two variables are needed, so space is O(1).",
cs=r'''using System;

int n = 5, a = 1, b = 2;  // ways to reach stair 1 and stair 2
for (int i = 3; i <= n; i++) (a, b) = (b, a + b);
Console.WriteLine(n == 1 ? a : b);''',
java=r'''public class Main {
    public static void main(String[] args) {
        int n = 5, a = 1, b = 2;  // ways to reach stair 1 and stair 2
        for (int i = 3; i <= n; i++) { int c = a + b; a = b; b = c; }
        System.out.println(n == 1 ? a : b);
    }
}''',
py=r'''n = 5
a, b = 1, 2  # ways to reach stair 1 and stair 2
for _ in range(3, n + 1):
    a, b = b, a + b
print(a if n == 1 else b)''',
cpp=r'''#include <iostream>
using namespace std;

int main() {
    int n = 5, a = 1, b = 2;  // ways to reach stair 1 and stair 2
    for (int i = 3; i <= n; i++) { int c = a + b; a = b; b = c; }
    cout << (n == 1 ? a : b) << endl;
}''')

add("Dynamic programming", "Medium", "Coin Change: with coins 1, 2 and 5, this finds the fewest coins that make 11. What does it print?", ["2", "3", "4", "11"], "3",
"dp[x] is the fewest coins for amount x: for each coin c, dp[x] = min(dp[x], dp[x - c] + 1). The answer is 5 + 5 + 1, which is 3 coins. Greedy happens to work for these coins but fails for others (like coins 1, 3, 4 and amount 6), which is why DP is used.",
cs=r'''using System;

int[] coins = { 1, 2, 5 };
int amount = 11;
int[] dp = new int[amount + 1];
Array.Fill(dp, amount + 1);
dp[0] = 0;
for (int x = 1; x <= amount; x++)
    foreach (int c in coins)
        if (c <= x) dp[x] = Math.Min(dp[x], dp[x - c] + 1);
Console.WriteLine(dp[amount] > amount ? -1 : dp[amount]);''',
java=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] coins = {1, 2, 5};
        int amount = 11;
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, amount + 1);
        dp[0] = 0;
        for (int x = 1; x <= amount; x++)
            for (int c : coins)
                if (c <= x) dp[x] = Math.min(dp[x], dp[x - c] + 1);
        System.out.println(dp[amount] > amount ? -1 : dp[amount]);
    }
}''',
py=r'''coins, amount = [1, 2, 5], 11
dp = [0] + [amount + 1] * amount
for x in range(1, amount + 1):
    for c in coins:
        if c <= x:
            dp[x] = min(dp[x], dp[x - c] + 1)
print(-1 if dp[amount] > amount else dp[amount])''',
cpp=r'''#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<int> coins = {1, 2, 5};
    int amount = 11;
    vector<int> dp(amount + 1, amount + 1);
    dp[0] = 0;
    for (int x = 1; x <= amount; x++)
        for (int c : coins)
            if (c <= x) dp[x] = min(dp[x], dp[x - c] + 1);
    cout << (dp[amount] > amount ? -1 : dp[amount]) << endl;
}''')

add("Dynamic programming", "Hard", "Edit Distance: this finds the fewest inserts, deletes or replaces that turn \"intention\" into \"execution\". What does it print?", ["4", "5", "6", "8"], "5",
"dp[i][j] is the cost to turn the first i letters of one word into the first j letters of the other. If the letters match, take dp[i-1][j-1]. Otherwise take 1 + the smallest of delete (dp[i-1][j]), insert (dp[i][j-1]) and replace (dp[i-1][j-1]). The answer is 5, in O(m × n) time.",
cs=r'''using System;

string a = "intention", b = "execution";
int m = a.Length, n = b.Length;
int[,] dp = new int[m + 1, n + 1];
for (int i = 0; i <= m; i++) dp[i, 0] = i;
for (int j = 0; j <= n; j++) dp[0, j] = j;
for (int i = 1; i <= m; i++)
    for (int j = 1; j <= n; j++)
        dp[i, j] = a[i - 1] == b[j - 1]
            ? dp[i - 1, j - 1]
            : 1 + Math.Min(dp[i - 1, j - 1], Math.Min(dp[i - 1, j], dp[i, j - 1]));
Console.WriteLine(dp[m, n]);''',
java=r'''public class Main {
    public static void main(String[] args) {
        String a = "intention", b = "execution";
        int m = a.length(), n = b.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 0; i <= m; i++) dp[i][0] = i;
        for (int j = 0; j <= n; j++) dp[0][j] = j;
        for (int i = 1; i <= m; i++)
            for (int j = 1; j <= n; j++)
                dp[i][j] = a.charAt(i - 1) == b.charAt(j - 1)
                    ? dp[i - 1][j - 1]
                    : 1 + Math.min(dp[i - 1][j - 1], Math.min(dp[i - 1][j], dp[i][j - 1]));
        System.out.println(dp[m][n]);
    }
}''',
py=r'''a, b = "intention", "execution"
m, n = len(a), len(b)
dp = [[0] * (n + 1) for _ in range(m + 1)]
for i in range(m + 1):
    dp[i][0] = i
for j in range(n + 1):
    dp[0][j] = j
for i in range(1, m + 1):
    for j in range(1, n + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = dp[i - 1][j - 1]
        else:
            dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1])
print(dp[m][n])''',
cpp=r'''#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    string a = "intention", b = "execution";
    int m = a.size(), n = b.size();
    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));
    for (int i = 0; i <= m; i++) dp[i][0] = i;
    for (int j = 0; j <= n; j++) dp[0][j] = j;
    for (int i = 1; i <= m; i++)
        for (int j = 1; j <= n; j++)
            dp[i][j] = a[i - 1] == b[j - 1]
                ? dp[i - 1][j - 1]
                : 1 + min({dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]});
    cout << dp[m][n] << endl;
}''')

# ---------------- 23. Trie ----------------
add("Trie", "Easy", "A trie (prefix tree) holds N words. What is the time to check whether a word of length L is in it?",
["O(L)", "O(log N)", "O(N · L)", "O(1)"], answer=0,
explanation="The search walks down one node per letter, so it takes O(L) no matter how many words are stored. That is why tries suit autocomplete and prefix search. A hash set also checks a whole word in about O(L) (to hash it), but it cannot answer \"which words start with ap?\" efficiently.")

add("Trie", "Medium", "This trie stores, in each node, how many words pass through it. How many words start with \"ap\"?", ["2", "3", "4", "1"], "3",
"While inserting, every node on the path adds 1 to its count. The node for \"a\" → \"p\" is passed by apple, app and apt, so its count is 3. Answering a prefix question then takes only O(length of the prefix).",
cs=r'''using System;
using System.Collections.Generic;

var root = new TrieNode();
foreach (var w in new[] { "apple", "app", "apt", "bat" }) {
    var node = root;
    foreach (char c in w) {
        if (!node.Next.ContainsKey(c)) node.Next[c] = new TrieNode();
        node = node.Next[c];
        node.Count++;
    }
}
int CountPrefix(string p) {
    var node = root;
    foreach (char c in p) {
        if (!node.Next.TryGetValue(c, out node)) return 0;
    }
    return node.Count;
}
Console.WriteLine(CountPrefix("ap"));

class TrieNode {
    public Dictionary<char, TrieNode> Next = new Dictionary<char, TrieNode>();
    public int Count;
}''',
java=r'''import java.util.*;

public class Main {
    static class TrieNode {
        Map<Character, TrieNode> next = new HashMap<>();
        int count;
    }
    static TrieNode root = new TrieNode();
    static int countPrefix(String p) {
        TrieNode node = root;
        for (char c : p.toCharArray()) {
            node = node.next.get(c);
            if (node == null) return 0;
        }
        return node.count;
    }
    public static void main(String[] args) {
        for (String w : new String[]{"apple", "app", "apt", "bat"}) {
            TrieNode node = root;
            for (char c : w.toCharArray()) {
                node = node.next.computeIfAbsent(c, k -> new TrieNode());
                node.count++;
            }
        }
        System.out.println(countPrefix("ap"));
    }
}''',
py=r'''class TrieNode:
    def __init__(self):
        self.next = {}
        self.count = 0

root = TrieNode()
for w in ["apple", "app", "apt", "bat"]:
    node = root
    for c in w:
        node = node.next.setdefault(c, TrieNode())
        node.count += 1

def count_prefix(p):
    node = root
    for c in p:
        if c not in node.next:
            return 0
        node = node.next[c]
    return node.count

print(count_prefix("ap"))''',
cpp=r'''#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
using namespace std;

struct TrieNode {
    unordered_map<char, TrieNode*> next;
    int count = 0;
};
TrieNode* root = new TrieNode();
int countPrefix(const string& p) {
    TrieNode* node = root;
    for (char c : p) {
        if (!node->next.count(c)) return 0;
        node = node->next[c];
    }
    return node->count;
}
int main() {
    for (string w : vector<string>{"apple", "app", "apt", "bat"}) {
        TrieNode* node = root;
        for (char c : w) {
            if (!node->next.count(c)) node->next[c] = new TrieNode();
            node = node->next[c];
            node->count++;
        }
    }
    cout << countPrefix("ap") << endl;
}''')

add("Trie", "Hard", "This inserts apple, app, apt, bat and bath into a trie and counts the nodes it creates (not counting the root). What does it print?", ["9", "10", "12", "18"], "10",
"Shared prefixes share nodes. apple creates 5 nodes. app reuses a-p-p and creates none. apt adds only t. bat creates 3 and bath adds only h. 5 + 0 + 1 + 3 + 1 = 10. 18 would be the total number of letters if nothing were shared.",
cs=r'''using System;
using System.Collections.Generic;

var root = new TrieNode();
int created = 0;
foreach (var w in new[] { "apple", "app", "apt", "bat", "bath" }) {
    var node = root;
    foreach (char c in w) {
        if (!node.Next.ContainsKey(c)) { node.Next[c] = new TrieNode(); created++; }
        node = node.Next[c];
    }
    node.IsWord = true;
}
Console.WriteLine(created);

class TrieNode {
    public Dictionary<char, TrieNode> Next = new Dictionary<char, TrieNode>();
    public bool IsWord;
}''',
java=r'''import java.util.*;

public class Main {
    static class TrieNode {
        Map<Character, TrieNode> next = new HashMap<>();
        boolean isWord;
    }
    public static void main(String[] args) {
        TrieNode root = new TrieNode();
        int created = 0;
        for (String w : new String[]{"apple", "app", "apt", "bat", "bath"}) {
            TrieNode node = root;
            for (char c : w.toCharArray()) {
                if (!node.next.containsKey(c)) { node.next.put(c, new TrieNode()); created++; }
                node = node.next.get(c);
            }
            node.isWord = true;
        }
        System.out.println(created);
    }
}''',
py=r'''class TrieNode:
    def __init__(self):
        self.next = {}
        self.is_word = False

root = TrieNode()
created = 0
for w in ["apple", "app", "apt", "bat", "bath"]:
    node = root
    for c in w:
        if c not in node.next:
            node.next[c] = TrieNode()
            created += 1
        node = node.next[c]
    node.is_word = True
print(created)''',
cpp=r'''#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
using namespace std;

struct TrieNode {
    unordered_map<char, TrieNode*> next;
    bool isWord = false;
};
int main() {
    TrieNode* root = new TrieNode();
    int created = 0;
    for (string w : vector<string>{"apple", "app", "apt", "bat", "bath"}) {
        TrieNode* node = root;
        for (char c : w) {
            if (!node->next.count(c)) { node->next[c] = new TrieNode(); created++; }
            node = node->next[c];
        }
        node->isWord = true;
    }
    cout << created << endl;
}''')
