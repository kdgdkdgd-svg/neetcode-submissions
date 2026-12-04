class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # nums = [3,2,2,3], val = 3
        ind = 0
        res = []
        while ind < len(nums):
            if nums[ind] != val:
                res.append(nums[ind])
            ind += 1
            nums[:len(res)] = res
        return len(res)
        
        