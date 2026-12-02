# Sorted array pair sum — hands-on Java exercise

**Goal:** Write the code yourself. Given a sorted array of integers and a target sum, return the indices of two different elements whose sum equals the target. Return `[-1, -1]` if no pair exists. Indices are zero-based. Do not use the same element twice.

**Method to implement:**

```java
int[] findPair(int[] numbers, int target)
```

**Examples:**

| Sorted input | Target | Expected indices | Explanation |
|---|---:|---|---|
| `[1, 2, 4, 7, 11]` | 9 | `[1, 3]` | `2 + 7 = 9` |
| `[1, 3, 5, 8]` | 9 | `[0, 3]` | `1 + 8 = 9` |
| `[1, 2, 4]` | 20 | `[-1, -1]` | No pair |
| `[2, 2, 3]` | 4 | `[0, 1]` | Two different positions |

**Constraints:** The input is sorted in ascending order and may contain duplicates. Assume the array is non-null. An empty array or a one-element array has no pair. Use `long` for the sum if you want to handle extreme `int` values safely.

**Your task:** Implement the method using two positions, one at each end. Decide which position to move after comparing the sum with the target. Aim for O(n) time and O(1) extra space. Write your own checks for the examples and for `[1, 1]` with target `2`. Explain why moving the chosen position cannot skip a valid answer.

**Status:** Assigned for independent coding; no solution code included.
