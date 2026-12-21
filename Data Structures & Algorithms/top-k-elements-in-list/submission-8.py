class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = 1 + hashmap.get(nums[i], 0)

        for num in range(k):
            most_count = 0
            most_index = 0
            for key in hashmap:
                if hashmap[key] >= most_count:
                    most_count = hashmap[key]
                    most_index = int(key)
            res.append(most_index)
            del hashmap[most_index]
        
        return res

            
