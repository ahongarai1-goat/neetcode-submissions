class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2=''.join(i for i in s if i.isalnum()).lower()
        if s2[0:] == s2[-1::-1]:
            return True
        else:
            return False


        