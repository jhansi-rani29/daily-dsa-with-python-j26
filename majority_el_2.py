class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 = 0
        c1 = 0
        cand2 = 0
        c2 = 0
        for num in nums:
            if num == cand1:
                c1 += 1
            elif num == cand2:
                c2 += 1
            elif c1 == 0:
                cand1, c1 = num, 1
            elif c2 == 0:
                cand2, c2 = num, 1
            else:
                c1 -= 1
                c2 -= 1
            
        c1,c2=0,0
        for num in nums:
            if num == cand1:
                c1 += 1
            elif num == cand2:
                c2 += 1
            
        res = []
        n = len(nums)
        threshold = n //3
        if c1 > threshold:
                
            res.append(cand1)
        if c2 > threshold:
            res.append(cand2)
        return res
       
