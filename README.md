# Mexican Wave Generator

A Python implementation of the classic "Mexican Wave" string manipulation challenge. The program simulates a stadium wave using a string of characters, where an uppercase letter represents a person standing up.

## 📋 Task Description

The goal of this function is to turn a given string into a Mexican Wave. The function receives a string and must return an array of strings where each letter takes a turn being capitalized to simulate the movement of a wave.

### 🛑 Rules
1. **Lowercase & Spaces:** The input string will always consist of lowercase letters and spaces.
2. **Empty Inputs:** The input string may be empty, in which case the function must return an empty array `[]`.
3. **Whitespace Handling:** If a character in the string is whitespace, the program passes over it as if it were an "empty seat" in the stadium (no capitalization occurs for that index).

## 🚀 Examples

### Example 1: Standard Word
* **Input:** `"wave"`
* **Output:** `["Wave", "wAve", "waVe", "wavE"]`

### Example 2: String with Spaces
* **Input:** `"hello world"`
* **Output:** 
```python
  [
    "Hello world", "hEllo world", "heLlo world", "helLo world", "hellO world",
    "hello World", "hello wOrld", "hello woRld", "hello worLd", "hello worlD"
  ]
