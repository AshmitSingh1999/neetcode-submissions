class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_map = {}
        for item in nums:
            if hash_map.get(item,False) == True :
                return True
            hash_map[item]=True
        
        return False

            
         