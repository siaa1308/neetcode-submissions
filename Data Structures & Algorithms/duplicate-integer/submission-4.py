# Solution 3 - making a HashSet, check if a number belongs to the set otherwise add it
# Time Complexity - O(n)
# Space Complecity - O(n)

class Solution:
    def hasDuplicate(self,nums:List[int])->bool:
        hashset = set()

        for n in nums:
            if n in hashset:
                return True 
            hashset.add(n)
        return False