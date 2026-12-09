class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen1 = {} #hashtable
        seen2 = {}

        #edge case = if they don't have the same len, then no point in checking

        if len(s) != len(t):
            return False
        
        for char in s:
            if char in seen1:
                seen1[char] += 1
            else:
                seen1[char] = 1
        
        for char in t:
            if char in seen2:
                seen2[char] += 1
            else:
                seen2[char] = 1
        
        if seen1 == seen2:
            return True
        else:
            return False