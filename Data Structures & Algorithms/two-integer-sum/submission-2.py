class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        for i,item in enumerate(nums): 
            if target-item in hash_map :
                return [hash_map[target-item],i]
            hash_map[item]=i