class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
    
        count_s = [0]* 26
        count_t = [0]* 26


        for a, b in zip(s, t): 
            count_s[ord(a) - ord('a')] += 1
            count_t[ord(b) - ord('a')] -= 1
        
        return count_s == count_t
        
        