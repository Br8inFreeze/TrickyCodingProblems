# Similar Password Problem

## 📜 Problem Statement

A password detection system considers a password **"similar"** if the number of vowels equals the number of consonants. The vowels are defined as 'a', 'e', 'i', 'o', and 'u'. All other lowercase English letters are consonants.

To make a password similar, you can perform an operation on any character:
* **Increment:** Change a character to the next one in the alphabet (e.g., 'f' becomes 'g').
* **Decrement:** Change a character to the previous one in the alphabet (e.g., 'f' becomes 'e').

**Note:** The character 'a' cannot be decremented, and 'z' cannot be incremented.

Your task is to find the **minimum total number of operations** required to make a given password similar.

---

## 📥 Input

* `password`: A string representing the password.

---

## 📤 Output

* An integer representing the minimum number of operations required to make the password similar.

---

## ✨ Example

**Input:**
`password = "hack"`

**Explanation:**
1.  The password "hack" has 1 vowel ('a') and 3 consonants ('h', 'c', 'k').
2.  The password length is 4. A similar password must have 4 / 2 = 2 vowels and 2 consonants.
3.  We need to convert one consonant into a vowel.
4.  The character 'h' can be changed to 'i' in one operation (h -> i).
5.  The resulting string is "iack", which has 2 vowels ('i', 'a') and 2 consonants ('c', 'k').
6.  The minimum number of operations is 1.

**Output:**
`1`

---

## 💻 Function Signature

Complete the function `countMinimumOperations` in the editor.

```java
/* Java */
public int countMinimumOperations(String password) {
    // Complete this function
}