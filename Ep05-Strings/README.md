# Ep 5: Strings – From Basics to Interview Problems

Video on [The DotNet Office on YouTube](https://www.youtube.com/@TheDotNetOffice): what a string is, string vs `char[]`, immutability in C#, common methods, `StringBuilder`, and the four string patterns interviewers ask again and again.

## Key ideas

- A string is a sequence of characters: `s[i]` and `s.Length` are **O(1)**.
- Strings in C# (and Java, Python) are **immutable**: `s[0] = 'j'` does not compile (CS0200). `ToUpper`, `Replace`, `+=` all create a **new** string.
- `s += x` in a loop copies everything every time → **O(n²)**. Use **`StringBuilder`** (amortized O(1) per `Append`, one `ToString()` at the end).
- Most string methods (`Trim`, `IndexOf`, `Contains`, `Split`, `Substring`) walk the string → **O(n)**, so calling them inside a loop can quietly make your code O(n²).

## Patterns

| Pattern | Problem | Idea | Time · Space |
|---------|---------|------|--------------|
| Frequency counting | count letters, First Unique Character (387) | `int[26]`, index `c - 'a'`; any chars → `Dictionary<char, int>` | O(n) · O(1) |
| Anagrams | Valid Anagram (242) | +1 for `s`, −1 for `t`, all zeros → true | O(n) · O(1) |
| Palindromes | Valid Palindrome (125) | two pointers, skip non letters/digits, compare lower case | O(n) · O(1) |
| Reversing | Reverse String (344), Reverse Words (151) | `char[]` + two pointers; split → reverse → join (or reverse twice) | O(n) · O(n) |

## Run it

**C#** (.NET 8 SDK or newer): `cd csharp && dotnet run -c Release`  
**Python** (3.8+): `cd python && python main.py`  
**Java** (11+): `cd java && javac Main.java && java Main`

Every version prints `PASS`/`FAIL` for the examples, then a timing demo of `+=` vs `StringBuilder` (Python: `+` vs list + `join`). Timings depend on your machine.

## Practice next

- [Valid Anagram (242)](https://leetcode.com/problems/valid-anagram/)
- [Valid Palindrome (125)](https://leetcode.com/problems/valid-palindrome/)
- [Reverse String (344)](https://leetcode.com/problems/reverse-string/)
- [Reverse Words in a String (151)](https://leetcode.com/problems/reverse-words-in-a-string/)
- [First Unique Character in a String (387)](https://leetcode.com/problems/first-unique-character-in-a-string/)

**Next episode:** Ep 6 — Recursion.
