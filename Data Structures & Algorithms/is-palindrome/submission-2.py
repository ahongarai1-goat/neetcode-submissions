class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        s2 = re.sub(r'[\W_]','',s).lower()
        if s2[0:] == s2[-1::-1]:
            return True 
        else:
            return False
        