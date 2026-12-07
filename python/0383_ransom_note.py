# Time : O(N + M) | Memory: O(1)
# Pattern : Hash Map(Dictionary)
# Note: Dictionary is similar to Map. Using .get(key, initial value) to avoid KeyError




class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        count = {}
        for ch in magazine:
            count[ch] = count.get(ch , 0) + 1
        
        for ch in ransomNote:
            if count.get(ch, 0) == 0:
                return False 
            count[ch] -= 1
        
        return True
