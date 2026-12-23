class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map= {}
        for idx,num in enumerate(nums):
            temp = target- num
            if temp in hash_map:
                return [hash_map[temp],idx]
            hash_map[num]=idx
        