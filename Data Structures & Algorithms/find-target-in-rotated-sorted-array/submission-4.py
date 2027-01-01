class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # originally sorted in ascending order
        # been rotated 1 to n times, last element to the front
        # input nums array, and a target that we have to find in the array within nums, if not return -1
        # solve in O(logn) time, binary search
        # output is the index of target within nums, -1 if not present

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (right + left) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target <= nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            
        return -1


