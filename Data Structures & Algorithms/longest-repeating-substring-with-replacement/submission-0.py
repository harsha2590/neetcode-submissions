class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res=0
        l=0
        charmap={}
        for r in range(len(s)):
            if s[r] in charmap:
                charmap[s[r]]+=1
            else:
                charmap[s[r]]=1
            while (r-l+1)-max(charmap.values())>k:
                charmap[s[l]]-=1
                if charmap[s[l]]==0:
                    del charmap[s[l]]
                l+=1
            res=max(res,r-l+1)
        return res
        