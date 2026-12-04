class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # nums = [3,2,2,3], val = 3
        ind = 0
        replace_cnt = 0
        while ind < len(nums):
            if nums[ind] == val:
                nums.remove(val)
                nums.append('_')
                replace_cnt += 1
            else:
                ind += 1
        return len(nums) - replace_cnt
        