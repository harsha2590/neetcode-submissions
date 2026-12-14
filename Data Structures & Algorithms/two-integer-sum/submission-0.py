class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i in range(len(nums)):
            more=target-nums[i]
            if more in d:
                l=[i,nums.index(more)]
                l.sort()
                return l
            if nums[i] in d:
                d[nums[i]]+=1
            else:
                d[nums[i]]=1
        return False                