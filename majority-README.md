Approach: Extended Boyer–Moore Voting Algorithm

Algorithm:

1. Initialize two candidates ("cand1", "cand2") and their counters ("c1", "c2") to zero.
2. Traverse the array:
   - If the current number matches "cand1", increment "c1".
   - Else if it matches "cand2", increment "c2".
   - Else if "c1 == 0", update "cand1" and set "c1 = 1".
   - Else if "c2 == 0", update "cand2" and set "c2 = 1".
   - Otherwise, decrement both counters.
3. Reset both counters to zero.
4. Traverse the array again and count the actual occurrences of both candidates.
5. Calculate the threshold as "n // 3".
6. Add candidates whose frequencies are strictly greater than the threshold to the result list.
7. Return the result.

Time Complexity: O(n) — Two traversals of the array.

Space Complexity: O(1) — Constant auxiliary space, excluding the result list.
