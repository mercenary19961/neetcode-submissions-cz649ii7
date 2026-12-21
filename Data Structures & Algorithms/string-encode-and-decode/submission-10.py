class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]: # "5#Hello5#World"
        i = 0
        res = []

        while i < len(s):
            j = i + 1
            while i < len(s) and s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            i = j + 1
            j += length + 1

            res.append(s[i:j])
            i = j 
        return res

    