
# Best Time to Buy and Sell Stock

**LeetCode Problem:** [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

### 1. Problem Description
Given an array `prices` where `prices[i]` represents the stock price on the ith day, find the maximum profit that can be achieved by buying on one day and selling on a future day.

If no profit is possible, return 0.

### 2. Approach – Single Pass (Greedy)

- Initialize `min_price` with infinity to track the minimum stock price.
- Initialize `max_profit` as 0.
- Traverse the prices array once.
- Calculate the potential profit by subtracting the minimum buying price from the current selling price.
- Update the minimum price whenever a lower price is found.
- Update the maximum profit whenever a higher profit is obtained.
- Return the maximum profit.

This approach ensures that we buy at the lowest price seen so far and sell at a later higher price.

### 3. Python Solution

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_profit = 0

        for i in range(len(prices)):
            profit = prices[i] - min_price
            min_price = min(min_price, prices[i])
            max_profit = max(max_profit, profit)

        return max_profit
```

### 4. Time Complexity

**O(n)** – We traverse the prices array only once. Each iteration performs constant-time operations.

### 5. Space Complexity

**O(1)** – We use only two additional variables, `min_price` and `max_profit`, regardless of the input size.

### 6. Dry Run

**Input:**
```python
prices = [7, 1, 5, 3, 6, 4]
```

| Day | Price | Minimum Price | Current Profit | Maximum Profit |
|---|---:|---:|---:|---:|
| 1 | 7 | 7 | -∞ | 0 |
| 2 | 1 | 1 | -6 | 0 |
| 3 | 5 | 1 | 4 | 4 |
| 4 | 3 | 1 | 2 | 4 |
| 5 | 6 | 1 | 5 | 5 |
| 6 | 4 | 1 | 3 | 5 |

**Output:**
```python
5
```

**Explanation:** Buy the stock at price 1 and sell it at price 6.

Maximum Profit = 6 - 1 = 5.

### 7. Key Learning

- Used the Greedy approach.
- Learned how to track the minimum value while traversing an array.
- Calculated the maximum profit in a single pass.
- Optimized the solution to O(n) time and O(1) auxiliary space.
