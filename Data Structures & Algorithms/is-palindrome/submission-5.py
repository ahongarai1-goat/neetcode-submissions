class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2=''.join(i for i in s if i.isalnum()).lower()
        l=0
        r=len(s2)-1
        while l < r:
            if s2[l] == s2[r]:
                l += 1
                r -= 1
            elif s2[l] != s2[r]:
                return False 
        return True 
        

        