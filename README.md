3Sum — LeetCode 15

Problem

Given an integer array "nums", return all unique triplets "[nums[i], nums[j], nums[k]]" such that:

- "i", "j", and "k" are distinct indices.
- The sum of the three numbers is zero.
- The solution must not contain duplicate triplets.

Problem link: "LeetCode 15 — 3Sum" (https://leetcode.com/problems/3sum/)

Difficulty: Medium

Language: Python

Approach

The solution uses sorting and the two-pointer technique.

1. Sort the array.
2. Iterate through the array, selecting one number as the first element of the triplet.
3. Use two pointers to find the remaining two numbers whose sum equals the negative of the selected number.
4. Skip duplicate values to avoid returning duplicate triplets.

Complexity

- Time Complexity: O(n²)
- Space Complexity: O(1) auxiliary space, excluding the output and sorting implementation.
