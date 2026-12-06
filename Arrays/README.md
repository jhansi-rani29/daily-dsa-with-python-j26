Subarray Sum Equals K

LeetCode: "560 – Subarray Sum Equals K" (https://leetcode.com/problems/subarray-sum-equals-k/)

Difficulty: Medium

Problem Description

Given an array of integers "nums" and an integer "k", return the total number of continuous subarrays whose sum equals "k".

Approach: Prefix Sum + HashMap

- Maintain a "current_sum" to calculate the cumulative sum while traversing the array.
- Use a HashMap to store the frequency of previously encountered prefix sums.
- For each element, check whether "current_sum - k" exists in the HashMap.
- If it exists, add its frequency to the count.
- Update the frequency of the current prefix sum in the HashMap.

Complexity Analysis

- Time Complexity: O(n) – The array is traversed once.
- Space Complexity: O(n) – The HashMap stores prefix sum frequencies.

Key Learning

Understood how prefix sums and HashMaps can be combined to efficiently count continuous subarrays with a target sum, without checking every possible subarray.
