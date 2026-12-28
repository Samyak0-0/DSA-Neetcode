class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        rev:str = ""
        org:str = ""
        for i in range(len(s)-1, -1, -1):
            char = s[i]
            if char.isalnum():
                rev += char.lower()
                org = char.lower() + org

        if rev == org:
            return True
        return False
