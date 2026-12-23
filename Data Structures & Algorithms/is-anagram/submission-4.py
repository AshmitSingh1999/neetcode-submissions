class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map ={}
        for char in s:
            hash_map[char]= 1 + hash_map.get(char,0)
        for char in t:
            hash_map[char]= hash_map.get(char,0) - 1 
        
        for item in hash_map.values():
            if item != 0:
                return False
        return True