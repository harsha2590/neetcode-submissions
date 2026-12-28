class Solution:
    def twoSum(self, arr: List[int], target: int) -> List[int]:
        left=0
        right=len(arr)-1
        while left<=right:
            if arr[left]+arr[right]==target:
                return [left+1,right+1]
            elif arr[left]+arr[right]>target:
                right-=1
            else:
                left+=1
        