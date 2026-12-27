class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # input is nums, positive integers
        # second input is target
        # return the minimal length of the subarray whose sum is greater than or equasl to the target
        # no subarray, return 0 instead

        # contiguous non empty sequence

        # [2,1,5,1,5,3] target is 10
        # output is 3
        # subarray, 5, 1, 5

        left = 0
        total = 0
        minimum = float("inf")
        mini = 0
        for right in range(len(nums)):
            total = total + nums[right]
            while total >= target:
                length = right - left + 1
                total = total - nums[left]
                left += 1
                minimum = min(minimum, length)
        
        if minimum == float("inf"):
            return mini
        else:
            return minimum