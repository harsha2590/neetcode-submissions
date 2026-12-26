class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=collections.defaultdict(list)
        for s in strs:
            chrarr=[0]*26
            for i in s:
                chrarr[ord(i)-ord('a')]+=1
            chrarr=tuple(chrarr)
            if chrarr in d:
                d[chrarr].append(s)
            else:
                d[chrarr]=[s]
        return list(d.values())




        