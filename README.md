# QA Automation technical task

Language: Python 3

## How to run

```
python main.py
```

The program asks for a number, a name and array elements in the console.

## Task 1. Algorithm

- If the number is greater than 7, the program prints `Hello`.
- If the name is `John`, it prints `Hello, John`, otherwise `There is no such name`.
- It prints the array elements that are multiples of 3. Enter whole numbers separated by spaces.

## Task 2. Bracket sequence

Given: `[((())()(())]]`

**Can this sequence be considered correct?**

No. The second bracket `(` is never closed: the first `]` appears while this `(` is still open.

**What needs to be changed to make it correct?**

Replace the first `]` with `)`:

`[((())()(()))]`
