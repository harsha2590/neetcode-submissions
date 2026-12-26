class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        heap=[]
        res=[]
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for key,val in d.items():
            heapq.heappush_max(heap,[val,key])
        while k>0:
            freq,ele=heapq.heappop_max(heap)
            res.append(ele)
            k-=1
        return res
        


        


        