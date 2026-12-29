class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map1={}
        map2={}
        for i in s1:
            if i in map1:
                map1[i]+=1
            else:
                map1[i]=1
        l=0
        for r in range(len(s2)):
            if s2[r] in map2:
                map2[s2[r]]+=1
            else:
                map2[s2[r]]=1
            while r-l+1>len(s1):
                map2[s2[l]]-=1
                if map2[s2[l]]==0:
                    del map2[s2[l]]
                l+=1
            if r-l+1==len(s1):
                if map1==map2:
                    return True
        return False



        