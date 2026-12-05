class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
    # arr = [2,4,5,3,1,2]
    # res = [2,2]
        res = []
        max_value = arr[-1]     # 3
        for ind in range(len(arr) - 1, -1, -1): # 3
            res.append(max_value)
            if arr[ind] > max_value:
                max_value = arr[ind]
        res[0] = -1
        return res[::-1]