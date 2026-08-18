# Solution 2 - Make a HashMap
# HashMap is basically a key - value pair made by a dictionary.
# Time Complexity - O(n)
# Space Complexity - O(n)

class Solution:
    def isAnagram (self,s:str,t:str)-> bool:
        countS={}
        countT={}

        for char in s:
            if char in countS:
                countS[char] += 1
            else:
                countS[char] = 1

        for char in t:
            if char in countT:
                countT[char] += 1
            else:
                countT[char] = 1

        return countS == countT

        
