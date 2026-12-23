class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap=[]
        for i in nums:
            heap.append(i)
        heapq.heapify_max(heap)
        while k>0:
            ans=heapq.heappop_max(heap)
            k-=1
        return ans



        