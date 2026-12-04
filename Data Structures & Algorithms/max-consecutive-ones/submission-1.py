class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_reps = 0
        reps = 0
        ind = 0
        # nums=[1,1,0,1,1,1]
        while ind < len(nums):
            if nums[ind] == 1:
                reps += 1
            else:
                if reps > max_reps:
                    max_reps = reps
                reps = 0
            ind += 1
        if reps > max_reps:
            max_reps = reps
        return max_reps