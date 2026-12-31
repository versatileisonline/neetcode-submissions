class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # create prefix sums, check if it's already 0 
        prefix = Counter({0: 1})
        result, current_sum = 0, 0

        for num in nums:
            current_sum += num
            result += prefix[current_sum - k]
            prefix[current_sum] += 1
        return result
        