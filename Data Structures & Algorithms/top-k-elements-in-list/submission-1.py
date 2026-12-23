class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        for item in nums:
            hashMap[item] = hashMap.get(item, 0) + 1
        
        temp = [[] for _ in range(len(nums)+1)]
        for key ,val in hashMap.items(): 
            temp[val].append(key)

        res = []
        for i in range(len(nums),0,-1):
            for num in temp[i]:
                res.append(num)
                if len(res)==k:
                    return res
            

        