class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.replace(" ","")
        
        new_s = ""
        for _s in s:
            if "a" <= _s <= "z" or "0"<=_s<="9":
                new_s+=_s

        left = 0
        right = len(new_s)-1

        while left <= right:
            if new_s[left] != new_s[right]:
                return False
            
            left += 1
            right -= 1
        return True
        print(new_s)
