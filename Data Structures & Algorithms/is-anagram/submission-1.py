class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}
        for char in s:
            if char in count:
                count[char]=count[char]+1
            else:
                count[char]=1
        count1 = {}
        for char in t:
            if char in count1:
                count1[char]=count1[char]+1
            else:
                count1[char]=1
        return count == count1
        