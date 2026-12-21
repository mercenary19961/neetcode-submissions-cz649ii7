class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        hashmap = {}
        for s in strs:
            sorted_s = ''.join(sorted(s))
            if not hashmap:
                hashmap[sorted_s] = []
                hashmap[sorted_s].append(s)
                continue

            if sorted_s in hashmap:
                hashmap[sorted_s].append(s)
            else:
                hashmap[sorted_s] = []
                hashmap[sorted_s].append(s)
            
        return list(hashmap.values())