class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        chararr=[0]*26
        for i in s:
            chararr[ord(i)-ord('a')]+=1
        for j in t:
            chararr[ord(j)-ord('a')]-=1
        for k in range(len(chararr)):
            if chararr[k]!=0:
                return False
        return True



        