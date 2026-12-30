class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not s or not t: return False
        if len(s) != len(t): return False

        f_arr = [0]*26

        for char in s: f_arr[ ord(char) - ord('a') ] +=1

        for char in t: 
            f_arr[ ord(char) - ord('a') ] -=1
            if f_arr[ ord(char) - ord('a') ] < 0: return False

        for count in f_arr: 
            if count != 0: return False
        return True