# 20. Valid Parentheses

**Difficulty:** Easy  
**Language:** Python 3  

## 📝 Problem Description
Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

## 💡 Approach: Stack & Hash Map
To solve this problem efficiently, we can use a **Stack** data structure combined with a dictionary (hash map) to keep track of the matching bracket pairs:
1. Iterate through each character in the string.
2. If the character is an opening bracket (exists as a key in our dictionary), push it onto the stack.
3. If it is a closing bracket (exists as a value), check the top of the stack:
   - If the stack is empty, or the top of the stack doesn't match the correct opening bracket for this closing bracket, return `False`.
4. After processing all characters, if the stack is empty, it means all brackets were matched correctly. Return `True`.

## ⏱️ Complexity Analysis
- **Time Complexity:** $O(n)$
  We traverse the string of length $n$ exactly once. Stack push and pop operations take $O(1)$ time.
- **Space Complexity:** $O(n)$
  In the worst-case scenario (e.g., all opening brackets like `((((`), the stack will grow to size $n$.

## 💻 Code Solution

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        exp = {
            '(': ')',
            '[': ']',
            '{': '}'
        }
        
        for char in s:
            if char in exp:
                stack.append(char)
            elif char in exp.values():
                if not stack or exp[stack.pop()] != char:
                    return False 
                    
        return len(stack) == 0
