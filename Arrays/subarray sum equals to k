class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        currsum=0
        count=0
        hashmap={0:1} #it stores freq of each prefix sum 
        for i in range(len(nums)):
            currsum+=nums[i]
            if currsum-k in hashmap: #to see if the currsum is in hashmap , if it is there then we found the sum=k
               count+= hashmap[currsum-k]
            hashmap[currsum]=hashmap.get(currsum, 0)+1 #to count that how mnay times a specific prefix sum seen.[freq]
        return count 
