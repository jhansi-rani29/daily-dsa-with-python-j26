intution behind this problem is : 
the questions stats that - merge num1 and num2 in non - descending order(ascending order) IN PLACE 
so, in nums1 we have 0's that indicates there are empty places we need to place elements from nums2 
the approach is TWO POINTERS 
take i, j i= m-1(last idx) , j = n-1(last idx) 
k - for merge in place (nums1[k]) 
take a while check both are >= 0 
check condition - nums1[i] > nums2[j] is yes then place it in k else j should be place in k 
move pointers 
place remaining elements along with adjusting places  
