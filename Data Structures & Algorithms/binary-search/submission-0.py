class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # sorted
        # input is sorted array of integers and an integer target
        # output runs the index of the target in nums, otherwise -1

        
        left = 0
        right = len(nums) - 1
        for num in range(len(nums)):
            mid = (right + left) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
        
        return -1
        