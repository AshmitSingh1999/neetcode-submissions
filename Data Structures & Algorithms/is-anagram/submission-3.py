class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        buf  = [[0,0] for _ in range(26)]

        for i in range(len(s)):
            buf[ord(s[i])-ord('a')][0] +=1 
            buf[ord(t[i])-ord('a')][1] +=1 

        for i in range(26):
            if buf[i][0] != buf[i][1]:
                return False
        return True